#!/usr/bin/env python3
r"""Layer, dependency and purity lint of a *Compute package.

The rules are the LINT dictionary of <Pkg>/qa/config.py. All keys are optional:

  run       list of commands run from the package root (package-specific linters)
  modules   {name: path} of the modules; or "glob" to discover them (name = file stem)
  optional  names in "modules" whose file may be absent
  layers    {name: layer}; a module may depend on lower layers only
  same_layer_ok  layers whose modules may also depend on their own layer
  base_only      layers whose modules may depend on layer 0 only
  allow     {name: {dependencies}}; used instead of "layers"
  requires  True: check the \RequirePackage edges
  external  packages outside the module list that any module may require
  extra     {name: {packages}} one module may require on top of its dependencies
  symbols   {"definition": regex, "reference": regex}: check command references
  forbid    list of {"pattern", "message", "except": {names}, "comments": bool,
            "drop": {name: regex removed before matching}}
  loader    {"file": path, "clist": True}: the clist loader lists exactly the modules
            {"file": path, "parts": folder}: \file_input:n loads exactly the .code.tex files
"""
import re
import subprocess
import sys
from pathlib import Path

from common import config, parser

COMMENT = re.compile(r"(?<!\\)%[^\n]*")
REQUIRE = re.compile(r"\\RequirePackage(?:\[[^\]]*\])?\{([^}]+)\}")


def allowed(rules: dict, name: str) -> set:
    if "allow" in rules:
        return set(rules["allow"].get(name, ()))
    layers = rules["layers"]
    own = layers[name]
    if own in rules.get("base_only", ()):
        return {m for m, layer in layers.items() if layer == 0}
    same = own in rules.get("same_layer_ok", ())
    return {m for m, layer in layers.items() if layer < own or (same and layer == own)}


def check_loader(root: Path, loader: dict, modules: dict) -> list:
    text = (root / loader["file"]).read_text(encoding="utf-8", errors="replace")
    if loader.get("clist"):
        loaded = set()
        for group in re.findall(r"\\clist_map_inline:nn\s*\{([^}]+)\}", text):
            loaded.update(x.strip() for x in group.split(",") if x.strip())
        if loaded != set(modules):
            return [f"unclassified loader modules: {sorted(loaded ^ set(modules))}"]
        return []
    folder = root / loader["parts"]
    loaded = re.findall(r"\\file_input:n\s*\{\s*([^}\s]+)\s*\}", text)
    errors = [f"missing file loaded by {loader['file']}: {r}" for r in loaded if not (folder / r).is_file()]
    errors += [f"loaded more than once: {r}" for r in sorted({r for r in loaded if loaded.count(r) > 1})]
    on_disk = {p.name for p in folder.glob("*.code.tex")}
    errors += [f"not loaded by {loader['file']}: {r}" for r in sorted(on_disk - set(loaded))]
    return errors


def lint(root: Path, rules: dict) -> list:
    errors = []
    for command in rules.get("run", ()):
        print("== " + " ".join(command), flush=True)
        if subprocess.run(command, cwd=root).returncode != 0:
            errors.append("failed: " + " ".join(command))

    modules = dict(rules.get("modules", {}))
    if "glob" in rules:
        found = {p.stem: p.relative_to(root).as_posix() for p in sorted(root.glob(rules["glob"]))}
        if not found:
            errors.append(f"no file matches {rules['glob']}")
        modules.update(found)

    sources = {}
    for name, rel in modules.items():
        path = root / rel
        if not path.is_file():
            if name not in rules.get("optional", ()):
                errors.append(f"missing module file: {rel}")
            continue
        sources[name] = path.read_text(encoding="utf-8")

    known = rules.get("layers", rules.get("allow"))
    if known is not None:
        for name in [n for n in sources if n not in known]:
            errors.append(f"{name}: unknown module, not registered in qa/config.py")
            del sources[name]

    symbols = rules.get("symbols")
    owners = {}
    if symbols:
        for name, source in sources.items():
            for symbol in re.findall(symbols["definition"], COMMENT.sub("", source)):
                owners[symbol] = name

    for name, source in sources.items():
        code = COMMENT.sub("", source)
        if rules.get("requires"):
            ok = allowed(rules, name) | set(rules.get("external", ())) | set(rules.get("extra", {}).get(name, ()))
            for group in REQUIRE.findall(code):
                for dep in (d.strip() for d in group.split(",")):
                    if dep and not dep.startswith("#") and dep not in ok:
                        errors.append(f"{name}: forbidden dependency '{dep}'")
        if symbols:
            ok = allowed(rules, name) | {name}
            for symbol in sorted(set(re.findall(symbols["reference"], code))):
                owner = owners.get(symbol)
                if owner and owner not in ok:
                    errors.append(f"{name}: forbidden dependency on {owner} via {symbol}")
        for rule in rules.get("forbid", ()):
            if name in rule.get("except", ()):
                continue
            text = source if rule.get("comments") else code
            drop = rule.get("drop", {}).get(name)
            if drop:
                text = re.sub(drop, "", text)
            match = re.search(rule["pattern"], text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                errors.append(f"{name}:{line}: {rule['message']}: {match.group()!r}")

    if "loader" in rules:
        errors += check_loader(root, rules["loader"], modules)
    return errors


def main() -> int:
    root = parser(__doc__).parse_args().package.resolve()
    errors = lint(root, config(root)["LINT"])
    for error in errors:
        print("LINT:", error)
    if errors:
        print(f"{root.name}: lint FAILED with {len(errors)} violation(s)")
        return 1
    print(f"{root.name}: lint passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
