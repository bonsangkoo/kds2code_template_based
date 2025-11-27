# Borderline Computational Classifications - Manual Review
**Date**: 2025-10-23
**Total**: 15/36 COMPUTATIONAL classifications need review

---

## Summary

These 15 sections were classified as COMPUTATIONAL by the LLM but have:
- Confidence < 0.90, OR
- Red flags (e.g., '고려하여', '시험')

**Action needed**: Review each section to confirm it's truly computational.

---

## Case 1: 4.1.1.2 (1) ①

**Title**: ①

**Confidence**: 0.85

**🚩 Red Flags**: 고려하여

**✓ Computational Keywords**: 곱한 값, 세장비, 지지하중 감소

**LLM Reason**: The section involves a calculation using the allowable compressive stress and effective cross-sectional area, with adjustments for slenderness ratio and pile joint effects.

**Korean Text**:
```
강말뚝 본체의 허용압축하중은 강재의 허용압축응력에 본체의 유효단면적을 곱한 값에 세장비(말뚝 지름에
대한 길이의 비) 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 2: 4.1.1.2 (1) ③ 다

**Title**: 다

**Confidence**: 0.90

**🚩 Red Flags**: 고려하여 결정한

**✓ Computational Keywords**: 곱한 값, 세장비, 지지하중 감소

**LLM Reason**: The section involves calculating the allowable compressive load by multiplying the allowable compressive stress by the cross-sectional area, and considering reductions due to slenderness and pile joints.

**Korean Text**:
```
(2) 기성 콘크리트말뚝
① RC(Reinforced Concrete)말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을
곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 3: 4.1.1.2 (2) ①

**Title**: ①

**Confidence**: 0.90

**🚩 Red Flags**: 고려하여

**✓ Computational Keywords**: 곱한 값, 세장비, 지지하중 감소

**LLM Reason**: The section involves a calculation using a mathematical formula to determine the allowable compressive load by multiplying the allowable compressive stress by the cross-sectional area, and considering reductions.

**Korean Text**:
```
RC(Reinforced Concrete)말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을
곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 4: 4.1.1.2 (2) ① 다

**Title**: 다

**Confidence**: 0.90

**🚩 Red Flags**: 고려하여 결정한

**✓ Computational Keywords**: 곱한 값, 프리스트레싱, 세장비, 지지하중 감소

**LLM Reason**: The section involves calculating allowable compressive load by multiplying allowable compressive stress with the cross-sectional area and considering prestressing effects, which is a clear arithmetic procedure.

**Korean Text**:
```
② PC(Prestressed Concrete)말뚝 및 PHC(Pretensioned spun High strength Concrete)말뚝 본체의 허
용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 프리스트레싱의 영향을 고려하고,
세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 5: 4.1.1.2 (2) ②

**Title**: ②

**Confidence**: 0.85

**🚩 Red Flags**: 고려하여 결정한다

**✓ Computational Keywords**: 곱한 값, 프리스트레싱의 영향을 고려

**LLM Reason**: The section involves arithmetic procedures by multiplying allowable compressive stress by the cross-sectional area and considers prestressing effects.

**Korean Text**:
```
PC(Prestressed Concrete)말뚝 및 PHC(Pretensioned spun High strength Concrete)말뚝 본체의 허
용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 프리스트레싱의 영향을 고려하고,
세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 6: 4.1.1.2 (2) ③ 다

**Title**: 다

**Confidence**: 0.85

**✓ Computational Keywords**: 허용압축하중, 산정, 합한 값, 세장비

**LLM Reason**: The section involves calculating allowable compressive loads separately for concrete and reinforcement, then summing these values and adjusting for slenderness effects.

**Korean Text**:
```
(3) 현장타설 콘크리트말뚝
① 현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
한 다음, 이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 7: 4.1.1.2 (3) ①

**Title**: ①

**Confidence**: 0.90

**🚩 Red Flags**: 고려하여

**✓ Computational Keywords**: 산정, 합한 값, 지지하중 감소

**LLM Reason**: The section involves calculating allowable compressive loads separately for concrete and reinforcement, then summing these values and adjusting for slenderness effects.

**Korean Text**:
```
현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
한 다음, 이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 8: 4.1.1.3 (3) ① 다

**Title**: 다

**Confidence**: 0.85

**🚩 Red Flags**: 시험시공말뚝 설치, 압축재하시험, 원위치시험

**✓ Computational Keywords**: 계산, 정역학적 지지력공식, 경험식

**LLM Reason**: The section mentions calculating axial ultimate compressive bearing capacity using static bearing capacity formulas or empirical formulas based on test results.

**Korean Text**:
```
② 공사 규모가 작거나 제반 여건상 시험시공말뚝 설치와 압축재하시험이 곤란한 경우에는 지반조사와 토질시
험 결과를 이용한 정역학적 지지력공식을 이용하거나, 표준관입시험, 정적관입시험, 공내재하시험 등과 같은 원
위치시험 결과를 이용한 경험식에 의하여 축방향 극한압축지지력을 계산할 수 있
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 9: 4.1.1.3 (3) ②

**Title**: ②

**Confidence**: 0.85

**🚩 Red Flags**: 시험시공말뚝 설치, 압축재하시험, 원위치시험

**✓ Computational Keywords**: 정역학적 지지력공식, 경험식, 계산

**LLM Reason**: The section describes the use of formulas and calculations to determine axial ultimate compressive bearing capacity using static bearing capacity formulas or empirical formulas based on test results.

**Korean Text**:
```
공사 규모가 작거나 제반 여건상 시험시공말뚝 설치와 압축재하시험이 곤란한 경우에는 지반조사와 토질시
험 결과를 이용한 정역학적 지지력공식을 이용하거나, 표준관입시험, 정적관입시험, 공내재하시험 등과 같은 원
위치시험 결과를 이용한 경험식에 의하여 축방향 극한압축지지력을 계산할 수 있다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 10: 4.1.1.4 (2)

**Title**: (2)

**Confidence**: 0.95

**🚩 Red Flags**: 재하시험을 하지 않는 경우

**✓ Computational Keywords**: 1/2, 1/3, min, 산정식에 의해 구해지는

**LLM Reason**: The section specifies a computational requirement by using algorithmic logic to select the smaller value between two calculated values and includes arithmetic operations.

**Korean Text**:
```
재하시험에 의한 허용압축지지력은 항복하중의 1/2 및 극한하중의 1/3 중 작은 값으로 하고, 재하시험을 하
지 않는 경우에는 지지력 산정식에 의해 구해지는 극한지지력의 1/3 중에서 가장 작은 값으로 한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 11: 4.1.1.4 (4)

**Title**: (4)

**Confidence**: 0.90

**🚩 Red Flags**: 해당 기준을 따른다

**✓ Computational Keywords**: 1% 이상, 최소 1개

**LLM Reason**: The section specifies a numerical threshold with a comparison operation for the minimum number of tests to be conducted.

**Korean Text**:
```
압축재하시험의 최소 실시수량은 지반조건에 큰 변화가 없는 경우 전체 말뚝 수량의 1% 이상(말뚝이 100개
미만인 경우에도 최소 1개)을 실시하되, 시설물별 기준에서 별도의 실시수량을 정하고 있는 경우 해당 기준을 따
른다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 12: 4.1.2.4 (1)

**Title**: (1)

**Confidence**: 0.85

**✓ Computational Keywords**: 감소시켜 결정한다

**LLM Reason**: The section involves modifying a value (횡방향 허용지지력) by reducing it using a coefficient (횡방향 지반반력계수), which implies a computational adjustment.

**Korean Text**:
```
주기적으로나 장기적으로 횡방향 하중을 받는 조건에서의 횡방향 허용지지력은 정적인 하중조건으로 결정된
횡방향 허용지지력에 횡방향 지반반력계수 등을 감소시켜 결정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 13: 4.1.3.2 (1)

**Title**: (1)

**Confidence**: 0.85

**✓ Computational Keywords**: 산정, 지반반력계수, 탄성지반, 보이론

**LLM Reason**: The section involves calculating the spring constant using the lateral subgrade reaction coefficient and beam theory on an elastic foundation, indicating a computational requirement.

**Korean Text**:
```
외말뚝의 축직각방향 스프링정수는 횡방향 지반반력계수를 이용하여 탄성지반 위의 보이론을 기초로 산정한
다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 14: 4.2.3.1 (2)

**Title**: (2)

**Confidence**: 0.85

**🚩 Red Flags**: 검토하여, 지반조사, 토질시험

**✓ Computational Keywords**: 계산, 탄성변위량, 압밀침하량

**LLM Reason**: The section specifies the calculation of elastic displacement and consolidation settlement, indicating computational requirements.

**Korean Text**:
```
지반변위량의 계산은 지반조사나 토질시험의 결과를 검토하여 이루어져야 한다. 지반변위량의 계산 시 사질
토의 경우는 탄성변위량을 구하고, 점성토의 경우는 탄성변위량과 압밀침하량을 구하여야 한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

## Case 15: 4.2.3.3 (1)

**Title**: (1)

**Confidence**: 0.85

**✓ Computational Keywords**: 산정, 지반탄성계수, 지반반력계수

**LLM Reason**: The section involves calculating ground reaction and elastic displacement using coefficients, indicating a computational requirement.

**Korean Text**:
```
기초에 작용하는 하중에 의한 지반반력 및 탄성변위량은 지반탄성계수나 지반반력계수를 사용하여 산정한다.
```

**Your Review**:
- [ ] ✅ KEEP - Truly computational
- [ ] ❌ REMOVE - Not computational
- [ ] 🤔 UNSURE - Needs discussion

**Notes**: _[Add your reasoning here]_

---

