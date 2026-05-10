// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
  site: 'https://s-core-poc.example.com',
  trailingSlash: 'never',
  build: {
    format: 'file', // emits /about.html instead of /about/index.html — better for .md sibling URLs
  },
  vite: {
    plugins: [tailwindcss()],
  },
  i18n: {
    defaultLocale: 'kr',
    locales: ['kr', 'en'],
    routing: {
      prefixDefaultLocale: false, // /<page> for kr, /en/<page> for en
    },
  },
});
