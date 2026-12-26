# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("nestor_romanovich",
       mention("r1:Журавкино/12-1-229/1795/household/15/member6", "nestor_romanovich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/10/groom", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m17/father", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m17/father", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m28/father", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m16/father", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f6/father", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m30/godfather", "nestor_romanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f17/relative1", "nestor_romanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member2", "nestor_romanovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/9/relative1", "nestor_romanovich_kochetkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member1", "nestor_romanovich"))

person("sergej_nestorovich_kochetkov",
       mention("r1:Журавкино/57-6-90/1816/birth/m17/child", "sergej_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member5", "sergej_nestorovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/1/groom", "sergej_nestorovich_kochetkov"),
       mention("r1:Журавкино/57-1-404/1835/birth/f23/godfather", "sergej_nestorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f6/father", "sergej_nestorovich_kochetkov"),
       mention("r1:Журавкино/57-6-181/1838/death/f9/relative1", "sergej_nestorovich_kochetkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member2", "sergej_nestorovich"))

person("praskovja_ivanovna_kochetkova",
       mention("r1:Журавкино/57-1-404/1835/marriage/1/bride", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f6/mother", "praskovja_ivanovna_kochetkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member8", "praskovja_ivanovna"))

# ai: Родился около 1811 года: в ревизии 1834 года ему 23. Возраст в ревизии 1850-го (двор 104)
# ai: завышен на восемь лет: ошибка при переписывании.
person("dmitrij_petrovich_kochetkov",
       mention("r1:Журавкино/57-6-124/1827/marriage/9/groom", "dmitrij_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m2/father", "dmitrij_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member8", "dmitrij_petrovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f8/father", "dmitrij_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m15/father", "dmitrij_petrovich_kochetkov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m8/father", "dmitrij_petrovich_kachetkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member6", "dmitrij_petrovich"),
       name=Name(surname="Кочетков", aliases=["Качетков"]))

# ai: Жена Дмитрия Петровича Кочеткова, мать его детей с 1832 по 1854 год. Отчество пишут
# ai: «Прокопьева» и «Прокофьева».
person("evdokija_prokopievna_kochetkova",
       mention("r1:Журавкино/57-6-124/1827/marriage/9/bride", "evdokija_prokopievna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m2/mother", "evdokija_prokopievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member9", "evdokija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f8/mother", "evdokija_prokopievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m15/mother", "evdokija_prokopievna_kochetkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m8/mother", "evdokija_prokofevna_kachetkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member14", "evdokija_prokopievna"),
       name=Name(surname="Кочеткова", aliases=["Прокофьевна", "Качеткова"]))

person("evdokija_sergeevna_kochetkova",
       mention("r1:Журавкино/57-6-181/1838/birth/f6/child", "evdokija_sergeevna_kochetkova"),
       mention("r1:Журавкино/57-6-181/1838/death/f9/deceased", "evdokija_sergeevna_kochetkova"))

person("marfa_iakimovna_kochetkova",
       mention("r1:Журавкино/57-1-406/1840/marriage/9/bride", "marfa_iakimovna_bjalugina"),
       mention("r1:Журавкино/57-1-423/1849/birth/f16/mother", "mavra_iakimovna_kochetkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member10", "marfa_iakimovna"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m41/mother", "marfa_iakimovna_kochetkova"))

# ai: В ревизиях 1834 и 1850 годов он без фамилии; в метрических книгах села фамилии становятся
# ai: обычными к концу 1830-х годов, и Кочетковым он впервые назван в 1839-м (№ 7).
person("potap_nestorovich_kochetkov",
       mention("r1:Журавкино/57-6-96/1818/birth/m28/child", "potap_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member6", "potap_nestorovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/7/witness4", "potap_nestorovich_kochetkov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/9/groom", "potap_nestorovich_kochetkov"),
       mention("r1:Журавкино/57-1-423/1849/birth/f16/father", "potap_nestorovich_kochetkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member3", "potap_nestorovich"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m41/father", "potap_nestorovich_kochetkov"))

person("mavra_dmitrievna_kochetkova",
       mention("r1:Журавкино/57-1-425а/1850/birth/m41/godmother", "mavra_dmitrievna_kochetkova"),
       mention("r1:Журавкино/57-6-378/1854/birth/f46/godmother", "mavra_dmitrievna_kochetkova"))
