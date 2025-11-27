import tomok

class KDS_4_2_3_1__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.1 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지반변위량의 계산'

    @tomok.rule_method
    def calculate_displacement(self, soil_type: str, elastic_displacement: float, compression: float = None) -> tomok.RuleUnitResult:
        '''지반변위량의 계산은 지반조사나 토질시험의 결과를 검토하여 이루어져야 한다. 지반변위량의 계산 시 사질
        토의 경우는 탄성변위량을 구하고, 점성토의 경우는 탄성변위량과 압밀침하량을 구하여야 한다.

        Args:
            soil_type (str): 토질의 종류 (사질토 또는 점성토)
            elastic_displacement (float): 탄성변위량
            compression (float): 압밀침하량 (점성토의 경우에만 필요)

        Returns:
            displacement (float): 지반변위량
        '''
        assert isinstance(soil_type, str)
        assert isinstance(elastic_displacement, float)
        if soil_type == '점성토':
            assert isinstance(compression, float)

        # Implement the computational logic from the Korean text
        if soil_type == '사질토':
            displacement = elastic_displacement
        elif soil_type == '점성토':
            displacement = elastic_displacement + compression
        else:
            raise ValueError('Invalid soil type')

        return tomok.RuleUnitResult(
            result_variables={
                "displacement": displacement
            })