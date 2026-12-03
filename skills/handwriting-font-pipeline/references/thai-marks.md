# Thai combining marks (need zero-width + anchors)

| Mark | Unicode | Position |
|---|---|---|
| ั | U+0E31 | above |
| ิ ี ึ ื | U+0E34–0E37 | above |
| ็ | U+0E47 | above |
| ่ ้ ๊ ๋ | U+0E48–0E4B | tone, above (stack over upper vowel) |
| ์ | U+0E4C | above |
| ุ ู | U+0E38–0E39 | below |
| ฺ | U+0E3A | below |

Tall consonants (ป ฝ ฟ ฬ) need shifted-left above-marks (`.narrow` variants or anchor adjustment).
Descending consonants (ฎ ฏ ญ ฐ) need below-mark shifting or glyph without tail (ญ → U+F70F style).
Test strings: ปี่ ฟ้า ฝั่ง ญี่ปุ่น กู้ ฎีกา ฐาน ป่ำ
