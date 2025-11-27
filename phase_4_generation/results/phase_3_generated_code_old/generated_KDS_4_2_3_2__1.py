import tomok

class KDS_4_2_3_2__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.2 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '케이슨 기초지반의 연직지반반력'

    @tomok.rule_method
    def calculate_vertical_ground_reaction(self, total_vertical_load: float, caisson_bottom_area: float) -> tomok.RuleUnitResult:
        '''케이슨 기초지반의 연직지반반력은 케이슨을 통하여 지반에 전달되는 모든 연직하중을 케이슨의 저면적으로
        나눈 값으로 한다.

        Args:
            total_vertical_load (float): 케이슨을 통하여 지반에 전달되는 모든 연직하중
            caisson_bottom_area (float): 케이슨의 저면적

        Returns:
            vertical_ground_reaction (float): 케이슨 기초지반의 연직지반반력
        '''
        assert isinstance(total_vertical_load, float)
        assert isinstance(caisson_bottom_area, float)

        # Implement the computational logic from the Korean text
        vertical_ground_reaction = total_vertical_load / caisson_bottom_area

        return tomok.RuleUnitResult(
            result_variables={{
                "vertical_ground_reaction": vertical_ground_reaction
            }}
        )