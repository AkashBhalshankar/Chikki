import test from "node:test";
import assert from "node:assert/strict";
import { languageForMessage } from "./languageDetect.js";

test("Telugu and Hindi script switch the language", () => {
  assert.equal(languageForMessage("ఆకాశ్ ప్రాజెక్ట్స్ గురించి చెప్పు", "en-IN"), "te-IN");
  assert.equal(languageForMessage("आकाश के प्रोजेक्ट बताओ", "en-IN"), "hi-IN");
  assert.equal(languageForMessage("tell me about his skills ఆకాశ్", "en-IN"), "te-IN");
});

test("Latin text keeps the chosen language", () => {
  assert.equal(languageForMessage("tell me about his skills", "te-IN"), "te-IN");
  assert.equal(languageForMessage("akash gurinchi cheppu", "hi-IN"), "hi-IN");
  assert.equal(languageForMessage("", "en-IN"), "en-IN");
});
