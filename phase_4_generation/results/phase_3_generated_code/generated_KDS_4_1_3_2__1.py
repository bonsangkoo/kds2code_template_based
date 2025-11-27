import tomok

class KDS_4_1_3_2__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.3.2 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝의 축직각방향 스프링정수'

    @tomok.rule_method
    def calculate_spring_constant(self, lateral_ground_reaction_coefficient: float, bouyancy: float) -> tomok.RuleUnitResult:
        '''외말뚝의 축직각방향 스프링정수는 횡방향 지반반력계수를 이용하여 탄성지반 위의 보이론을 기초로 산정한다.

        Args:
            lateral_ground_reaction_coefficient (float): 횡방향 지반반력계수
            bouyancy (float): 보이론

        Returns:
            spring_constant (float): 외말뚝의 축직각방향 스프링정수
        '''
        assert isinstance(lateral_ground_reaction_coefficient, float)
        assert isinstance(bouyancy, float)

        # Implement the computational logic from the Korean text
        spring_constant = lateral_ground_reaction_coefficient * bouyancy

        return tomok.RuleUnitResult(
            result_variables={
                "spring_constant": spring_constant
            })