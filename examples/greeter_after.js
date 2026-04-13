/**
 * Illustrative *after* sample: greeting construction separated from logging.
 * Run the CLI on `greeter_before.js` for a model-generated variant.
 */

/**
 * @param {string} userName
 * @param {string} [message]
 * @returns {string}
 */
function buildGreeting(userName, message) {
  let text = `Hello ${userName}`;
  if (message) {
    text += `, ${message}`;
  }
  return text;
}

/**
 * @param {string} userName
 * @param {string} [message]
 * @returns {number} Length of the printed greeting.
 */
function greetAndMeasure(userName, message) {
  const text = buildGreeting(userName, message);
  console.log(text);
  return text.length;
}

export { buildGreeting, greetAndMeasure };
