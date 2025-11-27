import tomok

class KDS_4_1_1_3__5(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (5)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝의 지지력'

    @tomok.rule_method
    def determine_pile_support(self, test_pile_result: bool, design_depth: float, pile_length: float, construction_method: str) -> tomok.RuleUnitResult:
        '''말뚝의 지지력은 시공의 영향이 크므로 본말뚝 시공 전에 시험시공말뚝을 설치하고 그 결과를 검토하여 설계
        심도, 말뚝길이, 시공방법 등의 적정성을 확인하여 결정한다.

        Args:
            test_pile_result (bool): 시험시공말뚝의 결과
            design_depth (float): 설계 심도
            pile_length (float): 말뚝의 길이
            construction_method (str): 시공 방법

        Returns:
            is_valid (bool): 말뚝의 지지력이 적절한지 여부
        '''
        assert isinstance(test_pile_result, bool)
        assert isinstance(design_depth, float)
        assert isinstance(pile_length, float)
        assert isinstance(construction_method, str)

        # This rule is a validation rule, but the actual validation logic is not specified in the text.
        # Assuming that if the test pile result is successful, the design is valid.
        is_valid = test_pile_result

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )