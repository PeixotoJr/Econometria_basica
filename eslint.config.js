// ESLint (flat config) para os laboratórios, o portal e os testes em JavaScript.
const js = require("@eslint/js");
const globals = require("globals");

module.exports = [
  { ignores: ["node_modules/", "build/", "_site/", "**/assets/katex/", "laboratorios/js/dados.js"] },
  js.configs.recommended,
  {
    files: ["laboratorios/**/*.js", "site/**/*.js"],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: "script",
      globals: { ...globals.browser, module: "writable", Econ: "readonly", Lab: "readonly",
        Grafico: "readonly", CORES: "readonly", DADOS: "readonly" },
    },
    rules: { "no-unused-vars": ["error", { args: "none" }], eqeqeq: "error", "no-var": "error",
      "prefer-const": "error" },
  },
  {
    files: ["tests/laboratorios/**/*.js", "eslint.config.js"],
    languageOptions: { sourceType: "commonjs", globals: globals.node },
  },
  {
    files: ["tests/laboratorios/**/*.mjs"],
    // page.evaluate() roda no navegador: document é global lá.
    languageOptions: { sourceType: "module", globals: { ...globals.node, ...globals.browser } },
  },
];
