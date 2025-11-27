import tomok

class KDS_4_2_3_3__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.2.3.3 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '기초에 작용하는 하중에 의한 지반반력 및 탄성변위량'

    @tomok.rule_method
    def calculate_ground_reaction_and_elastic_displacement(self, load: float, ground_elasticity_coefficient: float, ground_reaction_coefficient: float) -> tomok.RuleUnitResult:
        '''기초에 작용하는 하중에 의한 지반반력 및 탄성변위량을 지반탄성계수나 지반반력계수를 사용하여 산정한다.

        Args:
            load (float): 기초에 작용하는 하중
            ground_elasticity_coefficient (float): 지반탄성계수
            ground_reaction_coefficient (float): 지반반력계수

        Returns:
            ground_reaction (float): 지반반력
            elastic_displacement (float): 탄성변위량
        '''
        assert isinstance(load, float)
        assert isinstance(ground_elasticity_coefficient, float)
        assert isinstance(ground_reaction_coefficient, float)

        # Implement the computational logic from the Korean text
        ground_reaction = load * ground_reaction_coefficient
        elastic_displacement = load / ground_elasticity_coefficient

        return tomok.RuleUnitResult(
            result_variables={
                "ground_reaction": ground_reaction,
                "elastic_displacement": elastic_displacement
            }
        )