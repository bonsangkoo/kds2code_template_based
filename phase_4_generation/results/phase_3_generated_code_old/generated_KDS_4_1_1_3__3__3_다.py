import tomok

class KDS_4_1_1_3__3__3_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (3) ③ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '재하시험에 의한 축방향 허용압축지지력 결정'

    @tomok.rule_method
    def perform_compression_test(self):
        '''말뚝기초의 압축재하시험은 고정하중을 적재하거나 지반앵커의 인발저항력 또는 반력말뚝의 마찰력을 이용
        한 압축 정재하시험, 말뚝본체에 미리 설치된 가압잭(또는 가압셀)을 이용한 양방향재하시험, 동적하중을 재하하
        는 동재하시험 방법 등이 있으며 다음 사항을 고려하여 실시한
        '''
        pass