import tomok

class KDS_4_1_1_7__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.7 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '부주면마찰력의 크기'

    @tomok.rule_method
    def calculate_friction_force(self, neutral_face_position: float, ground_characteristics: float, pile_material_characteristics: float) -> tomok.RuleUnitResult:
        '''부주면마찰력의 크기는 중립면의 위치, 침하지반의 특성, 말뚝재료의 특성을 고려하여 산정한다.

        Args:
            neutral_face_position (float): 중립면의 위치
            ground_characteristics (float): 침하지반의 특성
            pile_material_characteristics (float): 말뚝재료의 특성

        Returns:
            friction_force (float): 부주면마찰력의 크기
        '''
        assert isinstance(neutral_face_position, float)
        assert isinstance(ground_characteristics, float)
        assert isinstance(pile_material_characteristics, float)

        # Implement the computational logic from the Korean text
        friction_force = neutral_face_position * ground_characteristics * pile_material_characteristics

        return tomok.RuleUnitResult(
            result_variables={
                "friction_force": friction_force
            }
        )