/**
 * S-Core PoC — Tailwind theme extension.
 * Mirrors design-system/tokens.css.
 * Imported by Phase 2 Astro app at site/tailwind.config.* — single source of truth.
 */
module.exports = {
  colors: {
    brand: {
      DEFAULT: '#0098C2',
      dark: '#0078A0',
      light: '#33ADD0',
      soft: '#E6F4F8',
      tint: '#F2F9FB',
    },
    accent: {
      DEFAULT: '#D63637',
      dark: '#B02526',
    },
    ink: {
      950: '#08152A',
      900: '#0A1A33',
      800: '#172A4D',
      700: '#1B2D5F',
      500: '#475569',
      400: '#64748B',
      300: '#94A3B8',
      100: '#333333',
    },
    paper: {
      DEFAULT: '#FFFFFF',
      alt: '#F7FAFC',
    },
  },
  fontFamily: {
    sans: ['"Pretendard Variable"', 'Pretendard', '"Noto Sans KR"', '"Noto Sans"', 'system-ui', 'sans-serif'],
  },
  fontSize: {
    'label': ['13px', { lineHeight: '18px', letterSpacing: '0.04em', fontWeight: '600' }],
    'body':  ['16px', { lineHeight: '26px' }],
    'h4':    ['20px', { lineHeight: '28px', letterSpacing: '-0.02em', fontWeight: '700' }],
    'h3':    ['28px', { lineHeight: '36px', letterSpacing: '-0.02em', fontWeight: '700' }],
    'h2':    ['36px', { lineHeight: '44px', letterSpacing: '-0.02em', fontWeight: '700' }],
    'h1':    ['48px', { lineHeight: '56px', letterSpacing: '-0.02em', fontWeight: '800' }],
    'display': ['64px', { lineHeight: '72px', letterSpacing: '-0.02em', fontWeight: '800' }],
  },
  letterSpacing: {
    'tight2': '-0.02em',
  },
  boxShadow: {
    'card':   '0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px rgba(15, 23, 42, 0.06)',
    'card-sm':'0 1px 2px rgba(15, 23, 42, 0.04)',
    'elevated':'0 12px 40px rgba(15, 23, 42, 0.10)',
    'brand-glow':'0 12px 40px rgba(0, 152, 194, 0.25)',
  },
  maxWidth: {
    'content': '1200px',
  },
  spacing: {
    'header': '60px',
    'section': '96px',
  },
};
