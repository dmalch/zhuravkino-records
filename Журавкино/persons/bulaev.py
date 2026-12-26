# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Урождённая Маркова (в записи венчания «Маркеева»); 16.04.1847 (№ 16), 20 лет, вышла за Петра
# ai: Игнатьевича Булаева.
person("mavra_stepanovna_markova",
       mention("r1:Журавкино/57-6-118/1826/birth/f19/child", "mavra_stepanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member6", "mavra_stepanovna"),
       mention("r1:Журавкино/57-1-413/1845/birth/m42/godmother", "mavra_stepanovna_markeeva"),
       mention("r1:Журавкино/57-6-304/1847/marriage/16/bride", "mavra_stepanovna_markeeva"),
       mention("r1:Журавкино/57-6-304/1847/birth/f19/mother", "mavra_stepanovna_bulaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/8/member7", "mavra_stepanovna"),
       name=Name(surname="Булаева", maiden="Маркова", aliases=["Маркеева"]))

person("efrosinija_egorovna_bulaevа",
       mention("r1:Журавкино/57-6-100/1820/marriage/8/bride", "efrosinija_egorovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f11/mother", "praskovja_egorovna_bulaeva"))

person("ignatij_mihajlovich_bulaev",
       mention("r1:Журавкино/57-6-100/1820/marriage/8/groom", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m25/father", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m7/relative1", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m47/father", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f11/father", "ignatij_mihajlovich_bulaev"),
       mention("r1:Журавкино/57-6-148/1832/birth/m31/godfather", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f23/relative1", "ignatij_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/8/member3", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f18/father", "ignatij_mihajlovich_bulaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m20/godfather", "ignatij_mihajlovich"),
       mention("r1:Журавкино/57-6-304/1847/marriage/16/relative1", "ignatij_mihajlovich_bulaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/8/member1", "ignatij_mihajlovich"))

person("marfa_ignatievna_bulaeva",
       mention("r1:Журавкино/57-6-148/1832/birth/f11/child", "marfa_ignatievna_bulaeva"),
       mention("r1:Журавкино/57-6-153/1833/death/f23/deceased", "marfa_ignatievna"))

person("feodosija_jakovlevna_bulaeva",
       mention("r1:Журавкино/12-1-1385/1834/household/8/member4", "feodosija"),
       mention("r1:Журавкино/57-6-181/1838/birth/f18/mother", "feodosija_jakovlevna_bulaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/8/member3", "feodosija_jakovlevna"))

person("petr_ignatievich",
       mention("r1:Журавкино/57-1-400/1828/birth/m47/child", "petr_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/8/member5", "petr_ignatievich"),
       mention("r1:Журавкино/57-6-304/1847/marriage/16/groom", "petr_ignatievich_bulaev"),
       mention("r1:Журавкино/57-6-304/1847/birth/f19/father", "petr_ignatievich_bulaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/8/member2", "petr_ignatievich"))
