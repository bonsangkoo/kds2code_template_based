import tomok

class KDS_4_1_1_3__6(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (6)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '암반에 근입된 대구경 현장타설말뚝에서 선단 소켓부가 인위적으로 거칠게 시공된 경우에는 굴착공벽의 거칠기를 평가하고 이를 고려하여 주면마찰력을 산정할 수 있다'

    @tomok.rule_method
    def calculate_friction_force(self, roughness: float, socket_diameter: float, socket_length: float) -> tomok.RuleUnitResult:
        '''굴착공벽의 거칠기를 평가하고 이를 고려하여 주면마찰력을 산정한다.

        Args:
            roughness (float): 굴착공벽의 거칠기
            socket_diameter (float): 소켓부의 지름
            socket_length (float): 소켓부의 길이

        Returns:
            friction_force (float): 주면마찰력
        '''
        assert isinstance(roughness, float)
        assert isinstance(socket_diameter, float)
        assert isinstance(socket_length, float)

        # 주면마찰력 = 거칠기 * 소켓부 지름 * 소켓부 길이
        friction_force = roughness * socket_diameter * socket_length

        return tomok.RuleUnitResult(
            result_variables={{
                "friction_force": friction_force
            }}
        )