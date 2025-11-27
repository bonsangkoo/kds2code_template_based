import tomok

class KDS_4_1_5_5__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.5.5 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '압축재하시험을 동재하시험방법으로 적용'

    @tomok.rule_method
    def validate_compression_test(self, equipment_performance: bool, equipment_suitability: bool, ground_condition: bool, pile_integrity: bool, bearing_capacity: bool, time_effect: bool, test_quality: bool) -> tomok.RuleUnitResult:
        '''압축재하시험을 동재하시험방법으로 적용할 경우 시공장비의 성능 확인, 장비의 적합성 판정, 지반조건 확
        인, 말뚝의 건전도 판정, 지지력 확인 등을 목적으로 실시하여야 하며, 4.1.1.4(1) ① 및 ②를 고려하여 말뚝지지
        력의 시간경과효과 및 시험품질을 검증할 수 있다.

        Args:
            equipment_performance (bool): 시공장비의 성능 확인
            equipment_suitability (bool): 장비의 적합성 판정
            ground_condition (bool): 지반조건 확인
            pile_integrity (bool): 말뚝의 건전도 판정
            bearing_capacity (bool): 지지력 확인
            time_effect (bool): 말뚝지지력의 시간경과효과 고려
            test_quality (bool): 시험품질 검증

        Returns:
            test_passed (bool): 시험 통과 여부
        '''
        assert isinstance(equipment_performance, bool)
        assert isinstance(equipment_suitability, bool)
        assert isinstance(ground_condition, bool)
        assert isinstance(pile_integrity, bool)
        assert isinstance(bearing_capacity, bool)
        assert isinstance(time_effect, bool)
        assert isinstance(test_quality, bool)

        # Implement the computational logic from the Korean text
        test_passed = equipment_performance and equipment_suitability and ground_condition and pile_integrity and bearing_capacity and time_effect and test_quality

        return tomok.RuleUnitResult(
            result_variables={
                "test_passed": test_passed
            }
        )