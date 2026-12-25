# Kiểm kê `GeoCompute`

Nguồn đầu vào: `docs/plans/plan-010/legacy-geo.md` (162 lệnh cũ).
Lưu ý plan-010 §6.3: Làm cuối; chia đối tượng theo hình (`Point`, `Line`, `Circle`, `Triangle`, `Polygon`, `Conic`, `Transform`, `Solid`).

## Đối tượng

### 1. `Point`
Nghĩa: Điểm trong mặt phẳng, trung điểm, chia đoạn, điểm liên hợp điều hòa, tọa độ barycentric/trilinear, khoảng cách.
Khóa nhập: `coords` (point), `form` (choice), `refs` (list<text>)
Trường: `x` (real), `y` (real), `distance` (real), `midpoint` (point), `barycentric` (list<real>)
Vẽ: có (`\GeoDrawPoint`).

### 2. `Line`
Nghĩa: Đường thẳng, đoạn thẳng, tia, vectơ, phân giác, vuông góc, song song, đường đối cực.
Khóa nhập: `points` (list<point>), `eq` (text), `form` (choice)
Trường: `a` (real), `b` (real), `c` (real), `slope` (real), `length` (real), `angle` (real)
Vẽ: có (`\GeoDrawLine`, `\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawVector`).

### 3. `Circle`
Nghĩa: Đường tròn, tiếp tuyến chung, phương tích, trục/tâm đẳng phương, đường tròn đặc biệt (Mixtilinear, Hagge, Terquem).
Khóa nhập: `center` (point), `radius` (real), `points` (list<point>)
Trường: `center` (point), `radius` (real), `area` (real), `circumference` (real), `power` (real)
Vẽ: có (`\GeoDrawCircle`).

### 4. `Triangle`
Nghĩa: Tam giác và các tâm/đường đặc biệt (ngoại tiếp, nội tiếp, trực tâm, Gergonne, Nagel, Simson, Steiner, Lemoine).
Khóa nhập: `vertices` (list<point>, bắt buộc)
Trường: `area` (real), `perimeter` (real), `sides` (list<real>), `angles` (list<real>), `circumcenter` (point), `incenter` (point), `orthocenter` (point), `centroid` (point)
Vẽ: có (`\GeoDrawPolygon`).

### 5. `Polygon`
Nghĩa: Đa giác phẳng, diện tích (có dấu), các đường thẳng Desargues, Monge, Newton, Pappus, Pascal.
Khóa nhập: `vertices` (list<point>, bắt buộc)
Trường: `area` (real), `signed-area` (real), `perimeter` (real), `is-convex` (bool)
Vẽ: có (`\GeoDrawPolygon`).

### 6. `Conic`
Nghĩa: Elip, hyperbol, parabol, cung tròn và hình quạt.
Khóa nhập: `form` (choice: ellipse, hyperbola, parabola, arc, sector), `center` (point), `params` (list<real>)
Trường: `eccentricity` (real), `foci` (list<point>), `area` (real), `arc-length` (real)
Vẽ: có (`\GeoDrawConic`, `\GeoDrawArc`, `\GeoDrawSector`).

### 7. `Transform`
Nghĩa: Phép biến hình phẳng (tịnh tiến, quay, đối xứng trục/tâm, đối xứng trượt, vị tự, nghịch đảo, đồng dạng xoắn).
Khóa nhập: `kind` (choice), `target` (text), `params` (list<real>), `center` (point)
Trường: `image` (point), `matrix` (list<list<real>>)
Vẽ: có.

### 8. `Solid`
Nghĩa: Hình học không gian (mặt phẳng, mặt cầu, khối đa diện).
Khóa nhập: `form` (choice: plane, sphere, solid), `center` (list<real>), `radius` (real)
Trường: `volume` (real), `surface-area` (real)
Vẽ: có (`\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`).

## Bảng đối chiếu toàn bộ 162 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\BookCircle` | `Circle` | đường tròn & phương tích |
| `\BookPoint` | `Point` | điểm & tọa độ |
| `\BookSegment` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\ExamCircle` | `bỏ` | lời giải / phiên bản / đề thi |
| `\ExamPoint` | `bỏ` | lời giải / phiên bản / đề thi |
| `\ExamSegment` | `bỏ` | lời giải / phiên bản / đề thi |
| `\GeoActivateLayers` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoAngle` | `Point` | phép dựng / tính toán hình học |
| `\GeoAngleBisector` | `Conic` | đường conic / cung / quạt |
| `\GeoAngleBisectorEx` | `Conic` | đường conic / cung / quạt |
| `\GeoArc` | `Conic` | đường conic / cung / quạt |
| `\GeoAssertBetween` | `lõi` | lệnh chung tccore |
| `\GeoAssertBisector` | `lõi` | lệnh chung tccore |
| `\GeoAssertCollinear` | `lõi` | lệnh chung tccore |
| `\GeoAssertConcurrent` | `lõi` | lệnh chung tccore |
| `\GeoAssertConcyclic` | `lõi` | lệnh chung tccore |
| `\GeoAssertEqualDistances` | `lõi` | lệnh chung tccore |
| `\GeoAssertEqualPower` | `lõi` | lệnh chung tccore |
| `\GeoAssertInside` | `lõi` | lệnh chung tccore |
| `\GeoAssertMidpoint` | `lõi` | lệnh chung tccore |
| `\GeoAssertOrthogonal` | `lõi` | lệnh chung tccore |
| `\GeoAssertParallel` | `lõi` | lệnh chung tccore |
| `\GeoAssertPower` | `lõi` | lệnh chung tccore |
| `\GeoAssertSupplementary` | `lõi` | lệnh chung tccore |
| `\GeoAssertTangent` | `lõi` | lệnh chung tccore |
| `\GeoAutoClip` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoAutoLabel` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoBitangents` | `Circle` | đường tròn & phương tích |
| `\GeoCalc` | `Point` | phép dựng / tính toán hình học |
| `\GeoCircle` | `Circle` | đường tròn & phương tích |
| `\GeoCircumcenterFromPoints` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoClearWorkspace` | `lõi` | lệnh chung tccore |
| `\GeoClipVal` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoCodeRule` | `Point` | phép dựng / tính toán hình học |
| `\GeoConic` | `Conic` | đường conic / cung / quạt |
| `\GeoDefineTheme` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoDesarguesAxis` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoDistance` | `Point` | phép dựng / tính toán hình học |
| `\GeoDistanceVal` | `Point` | phép dựng / tính toán hình học |
| `\GeoDivideSegment` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoDraw` | `Point` | phép dựng / tính toán hình học |
| `\GeoDrawArc` | `Conic` | đường conic / cung / quạt |
| `\GeoDrawCircle` | `Circle` | đường tròn & phương tích |
| `\GeoDrawConic` | `Conic` | đường conic / cung / quạt |
| `\GeoDrawLabel` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoDrawLine` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoDrawLocus` | `Point` | phép dựng / tính toán hình học |
| `\GeoDrawPlane` | `Solid` | hình học không gian |
| `\GeoDrawPoint` | `Point` | điểm & tọa độ |
| `\GeoDrawPolygon` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoDrawRay` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoDrawSector` | `Conic` | đường conic / cung / quạt |
| `\GeoDrawSegment` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoDrawSolid` | `Solid` | hình học không gian |
| `\GeoDrawSphere` | `Solid` | hình học không gian |
| `\GeoDrawVector` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoDrozFarnyLine` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoEllipse` | `Conic` | đường conic / cung / quạt |
| `\GeoExMixtilinearCircle` | `Conic` | đường conic / cung / quạt |
| `\GeoExportCoords` | `lõi/export` | hoãn tới R5 nếu cần |
| `\GeoGergonnePoint` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoGet` | `lõi` | lệnh chung tccore |
| `\GeoGlideReflection` | `Transform` | phép biến hình |
| `\GeoGrid` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoHaggeCircle` | `Circle` | đường tròn & phương tích |
| `\GeoHarmonicConjugate` | `Point` | điểm & tọa độ |
| `\GeoHarmonicPoint` | `Point` | điểm & tọa độ |
| `\GeoHomotheticCenter` | `Point` | phép dựng / tính toán hình học |
| `\GeoHomothety` | `Transform` | phép biến hình |
| `\GeoHomothetyCenter` | `Transform` | phép biến hình |
| `\GeoHyperbola` | `Conic` | đường conic / cung / quạt |
| `\GeoIfClipActive` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfCollinear` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoIfConcurrent` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfConcyclic` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfDefined` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfInside` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfParallel` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoIfPerpendicular` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoIfTangent` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfThemesOn` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIfType` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoIncenterAndContacts` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoInversion` | `Transform` | phép biến hình |
| `\GeoLegendBox` | `lõi` | lệnh chung tccore |
| `\GeoLemoineAxis` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoLine` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoLocusPlot` | `Point` | phép dựng / tính toán hình học |
| `\GeoMarkAngle` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoMarkEqual` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoMarkEqualSegments` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoMarkLength` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoMarkParallel` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoMarkRightAngle` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoMidpoint` | `Point` | điểm & tọa độ |
| `\GeoMiquelPoint` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoMongeLine` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoNagelPoint` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoNewtonLine` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoNum` | `Point` | phép dựng / tính toán hình học |
| `\GeoOptimize` | `Point` | phép dựng / tính toán hình học |
| `\GeoOrthocenter` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoOrthopole` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoPappusLine` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoParabola` | `Conic` | đường conic / cung / quạt |
| `\GeoPascalLine` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoPerpendicularLineFromPoints` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoPlane` | `Solid` | hình học không gian |
| `\GeoPoint` | `Point` | điểm & tọa độ |
| `\GeoPointBarycentric` | `Point` | điểm & tọa độ |
| `\GeoPointReflect` | `Point` | điểm & tọa độ |
| `\GeoPointReflection` | `Transform` | phép biến hình |
| `\GeoPointTrilinear` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoPolarLine` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoPolePoint` | `Point` | điểm & tọa độ |
| `\GeoPolygonArea` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoPolygonSignedArea` | `Polygon` | đa giác & định lý xạ ảnh |
| `\GeoPower` | `Circle` | đường tròn & phương tích |
| `\GeoPrint` | `lõi` | lệnh chung tccore |
| `\GeoPrintLegend` | `bỏ` | lời giải / phiên bản / đề thi |
| `\GeoRadicalAxis` | `Circle` | đường tròn & phương tích |
| `\GeoRadicalCenter` | `Circle` | đường tròn & phương tích |
| `\GeoRealize` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoReflection` | `Transform` | phép biến hình |
| `\GeoRequireVersion` | `bỏ` | lời giải / phiên bản / đề thi |
| `\GeoRotation` | `Transform` | phép biến hình |
| `\GeoSchifflerPoint` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoScopeBegin` | `lõi` | lệnh chung tccore |
| `\GeoScopeEnd` | `lõi` | lệnh chung tccore |
| `\GeoSector` | `Conic` | đường conic / cung / quạt |
| `\GeoSetSeed` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoSetup` | `lõi` | lệnh chung tccore |
| `\GeoSetupPop` | `lõi` | lệnh chung tccore |
| `\GeoSetupPush` | `lõi` | lệnh chung tccore |
| `\GeoSimilarityCenter` | `Transform` | phép biến hình |
| `\GeoSimsonLine` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoSolve` | `Point` | phép dựng / tính toán hình học |
| `\GeoSphere` | `Solid` | hình học không gian |
| `\GeoSpiral` | `Transform` | phép biến hình |
| `\GeoSpiralCenter` | `Transform` | phép biến hình |
| `\GeoSteinerLine` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoSweep` | `Point` | phép dựng / tính toán hình học |
| `\GeoTangentLength` | `Circle` | đường tròn & phương tích |
| `\GeoTerquemCircle` | `Circle` | đường tròn & phương tích |
| `\GeoTerquemPoint` | `Circle` | đường tròn & phương tích |
| `\GeoTerquemPoints` | `Circle` | đường tròn & phương tích |
| `\GeoTheme` | `lõi` | lệnh chung tccore |
| `\GeoThemeStyle` | `lõi` | lệnh chung tccore |
| `\GeoToBarycentric` | `Point` | điểm & tọa độ |
| `\GeoTranslation` | `Transform` | phép biến hình |
| `\GeoTriangle` | `Triangle` | tam giác & điểm/đường đặc biệt |
| `\GeoTypeOf` | `Point` | phép dựng / tính toán hình học |
| `\GeoVal` | `lõi` | lệnh chung tccore |
| `\GeoValCheck` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoValP` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoValStrict` | `lõi` | lệnh chung tccore |
| `\GeoVector` | `Line` | đường thẳng, tia, đoạn, vectơ |
| `\GeoVerbatimSetup` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\GeoVersion` | `bỏ` | lời giải / phiên bản / đề thi |
| `\GeoVersionDate` | `bỏ` | lời giải / phiên bản / đề thi |
| `\GeoViewport` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
| `\MystyleMarkAngle` | `lõi/draw` | tiện ích vẽ / kiểm tra chung |
