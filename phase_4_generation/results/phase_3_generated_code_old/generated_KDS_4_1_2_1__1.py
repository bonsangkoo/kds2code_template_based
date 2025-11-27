import tomok

class KDS_4_1_2_1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.2.1 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝의 횡방향 지지력'

    @tomok.rule_method
    def calculate_pile_lateral_resistance(self, shear_stress: float, allowable_shear_stress: float, lateral_displacement: float, allowable_displacement: float) -> tomok.RuleUnitResult:
        '''말뚝의 횡방향 지지력은 말뚝에 발생하는 휨응력이 말뚝재료의 허용휨응력 이내가 되는 값이며, 말뚝머리의
        횡방향 변위량이 상부구조에서 정해지는 허용변위량을 넘어서지 않는 조건을 만족시키는 가장 큰 값으로 한다.

        Args:
            shear_stress (float): 말뚝에 발생하는 휨응력
            allowable_shear_stress (float): 말뚝재료의 허용휨응력
            lateral_displacement (float): 말뚝머리의 횡방향 변위량
            allowable_displacement (float): 상부구조에서 정해지는 허용변위량

        Returns:
            max_lateral_resistance (float): 말뚝의 횡방향 지지력
        '''
        assert isinstance(shear_stress, float)
        assert isinstance(allowable_shear_stress, float)
        assert isinstance(lateral_displacement, float)
        assert isinstance(allowable_displacement, float)

        # Check if shear stress is within allowable shear stress
        is_shear_stress_valid = shear_stress <= allowable_shear_stress

        # Check if lateral displacement is within allowable displacement
        is_displacement_valid = lateral_displacement <= allowable_displacement

        # Calculate the maximum lateral resistance satisfying both conditions
        max_lateral_resistance = min(shear_stress, lateral_displacement) if is_shear_stress_valid and is_displacement_valid else 0

        return tomok.RuleUnitResult(
            result_variables={
                "max_lateral_resistance": max_lateral_resistance
            }
        )