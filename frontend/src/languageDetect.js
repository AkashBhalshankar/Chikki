// Picks the reply language from the script a visitor wrote in. Telugu and Devanagari letters are unambiguous;
// anything in Latin letters keeps the language already chosen (romanised Telugu or Hindi is common).
const TELUGU = /[ఀ-౿]/g;
const DEVANAGARI = /[ऀ-ॿ]/g;

export function languageForMessage(text = "", current = "en-IN") {
  const telugu = (text.match(TELUGU) || []).length;
  const hindi = (text.match(DEVANAGARI) || []).length;
  if (telugu === 0 && hindi === 0) return current;
  return telugu >= hindi ? "te-IN" : "hi-IN";
}
