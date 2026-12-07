export type DocumentCategoryId = 'book' | 'paper' | 'business' | 'education';

export interface DocumentStyleOption {
  id: string;
  categoryId: DocumentCategoryId;
  name: string;
  englishName: string;
  badge: string;
  primaryColor: string;
  accentColor: string;
  fontType: 'serif' | 'sans' | 'hybrid';
  fontName: string;
  description: string;
  features: string[];
  documentClass: 'report' | 'article' | 'book';
  classOptions: string;
  themeStyleParam: string;
  customPackageName?: string;
  customPackageOptions?: string;
  requiredEngine?: 'pdflatex' | 'xelatex' | 'lualatex' | 'latexmk';
  sampleTemplate: string;
}

export interface DocumentCategory {
  id: DocumentCategoryId;
  name: string;
  subtitle: string;
  iconName: string;
  description: string;
  styles: DocumentStyleOption[];
}
