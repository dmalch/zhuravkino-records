# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Дочь Михаила Кузьмича Какаева. В 1840 году, 17 лет, под именем «Марфа» вышла за Никифора
# ai: Максимовича Чудаева; с 1841-го его жена в записях «Мавра Михайлова».
person("mavra_mihajlovna_chudaeva",
       mention("r1:Журавкино/57-1-406/1840/marriage/12/bride", "marfa_mihajlovna_kakaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/m39/mother", "mavra_mihajlovna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member11", "mavra_mihajlovna"),
       name=Name(aliases=["Марфа"]))
