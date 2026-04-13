/**
 * Calculadora de ejemplo *bien hecha*: operaciones puras, validación explícita,
 * constantes en lugar de magia, y JSDoc. Puedes pasar `calculator_before.js`
 * por el CLI para obtener otra variante generada por el modelo.
 */

/** @typedef {'+' | '-' | '*' | '/'} BinaryOperator */

/** @enum {BinaryOperator} */
const Operator = {
  ADD: "+",
  SUBTRACT: "-",
  MULTIPLY: "*",
  DIVIDE: "/",
};

/**
 * @param {string} raw
 * @returns {{ left: number, op: BinaryOperator, right: number } | null}
 */
function parseBinaryExpression(raw) {
  const trimmed = raw.trim();
  for (const op of Object.values(Operator)) {
    const parts = trimmed.split(op);
    if (parts.length === 2) {
      return { left: Number(parts[0]), op, right: Number(parts[1]) };
    }
  }
  return null;
}

/**
 * @param {number} n
 * @returns {boolean}
 */
function isFiniteNumber(n) {
  return typeof n === "number" && Number.isFinite(n);
}

/**
 * Evalúa una única operación binaria entre dos números finitos.
 *
 * @param {number} left
 * @param {BinaryOperator} op
 * @param {number} right
 * @returns {number}
 * @throws {Error} Si los operandos no son finitos, el operador no es válido, o hay división por cero.
 */
function evaluateBinary(left, op, right) {
  if (!isFiniteNumber(left) || !isFiniteNumber(right)) {
    throw new Error("Operandos deben ser números finitos.");
  }
  switch (op) {
    case Operator.ADD:
      return left + right;
    case Operator.SUBTRACT:
      return left - right;
    case Operator.MULTIPLY:
      return left * right;
    case Operator.DIVIDE:
      if (right === 0) {
        throw new Error("División por cero.");
      }
      return left / right;
    default: {
      const _exhaustive = op;
      throw new Error(`Operador no soportado: ${_exhaustive}`);
    }
  }
}

/**
 * Servicio de dominio: parsea y evalúa una expresión tipo "a+b" (un solo operador).
 *
 * @param {string} expression
 * @returns {number}
 */
function evaluateExpression(expression) {
  const parsed = parseBinaryExpression(expression);
  if (!parsed) {
    throw new Error('Formato inválido: use "a+b", "a-b", "a*b" o "a/b".');
  }
  return evaluateBinary(parsed.left, parsed.op, parsed.right);
}

/**
 * Calculadora con estado mínimo (último resultado) y registro en consola opcional.
 * SRP: esta clase orquesta; el cálculo real vive en funciones puras.
 */
class Calculator {
  /** @param {number} [initialValue=0] */
  constructor(initialValue = 0) {
    /** @private @type {number} */
    this._lastResult = initialValue;
  }

  /** @returns {number} */
  get lastResult() {
    return this._lastResult;
  }

  /**
   * Evalúa una expresión y guarda el resultado internamente.
   *
   * @param {string} expression
   * @param {{ log?: boolean }} [options]
   * @returns {number}
   */
  evaluate(expression, options = {}) {
    const value = evaluateExpression(expression);
    this._lastResult = value;
    if (options.log) {
      console.log(`entrada: ${expression} → ${value}`);
    }
    return value;
  }
}

export { Calculator, Operator, evaluateBinary, evaluateExpression, parseBinaryExpression };
