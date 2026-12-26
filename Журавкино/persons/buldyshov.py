# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("juliana_maksimovna_buldyshova",
       mention("r1:Журавкино/57-1-397/1823/birth/f6/godmother", "juliana_maksimovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f3/godmother", "juliana_maksimovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f2/godmother", "juliana_maksimovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f21/godmother", "juliana_maksimovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/4/bride", "juliana_maksimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m23/mother", "juliana_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member7", "juliana"),
       mention("r1:Журавкино/57-6-168/1836/birth/m18/mother", "juliana_maksimovna_buldyshova"),
       mention("r1:Журавкино/57-6-172/1837/birth/m21/mother", "juliana_maksimovna_buldyshova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f13/mother", "juliana_maksimovna_buldyshova"))

person("anton_matveevich_buldyshov",
       mention("r1:Журавкино/57-6-148/1832/marriage/4/groom", "anton_matveevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m23/father", "anton_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member6", "anton_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m18/father", "anton_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-172/1837/birth/m21/father", "anton_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f13/father", "anton_matveevich_buldyshov"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member5", "anton_matveevich"))

# ai: Родился в 1808 году, венчан в 1828-м. Невеста в записи о венчании — «Марфа Иванова», в записях
# ai: 1837–1850 годов жена — Марфа Павловна.
person("ivan_matveevich_buldyshov",
       mention("r1:Журавкино/57-6-65/1808/birth/m13/child", "ivan_matveevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/6/groom", "ivan_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member4", "ivan_matveevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m7/father", "ivan_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-172/1837/death/m30/relative1", "ivan_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-181/1838/birth/m33/father", "ivan_matveevich_buldyshov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f13/godfather", "ivan_matveevich_buldyshov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m19/father", "ivan_matveevich_buldyshev"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member2", "ivan_matveevich"),
       name=Name(surname="Булдышов", aliases=["Булдышев"]))

person("arsenij_ivanovich_buldyshov",
       mention("r1:Журавкино/57-6-172/1837/birth/m7/child", "arsenij_ivanovich_buldyshov"),
       mention("r1:Журавкино/57-6-172/1837/death/m30/deceased", "arsenij_ivanovich_buldyshov"))

person("marfa_pavlovna_buldyshova",
       mention("r1:Журавкино/57-1-400/1828/marriage/6/bride", "marfa_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member5", "marfa"),
       mention("r1:Журавкино/57-6-172/1837/birth/m7/mother", "marfa_pavlovna_buldyshova"),
       mention("r1:Журавкино/57-6-181/1838/birth/m33/mother", "marfa_pavlovna_buldyshova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m19/mother", "marfa_pavlovna_buldysheva"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member9", "marfa_pavlovna"),
       name=Name(aliases=["Ивановна", "Булдышева"]))

person("kliment_matveevich_buldyshov",
       mention("r1:Журавкино/57-1-395/1817/birth/m2/child", "kliment_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member9", "kliment_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f22/godfather", "kliment_matveevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/15/groom", "kliment_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-181/1838/birth/m4/godfather", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/57-6-181/1838/birth/f42/father", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f27/godfather", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m9/father", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m18/godfather", "kliment_matveevich_buldyshov"),
       mention("r1:Журавкино/57-6-225/1841/death/m9/relative1", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m23/father", "kliment_matveevich_buldyshev"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member7", "kliment_matveevich"),
       name=Name(surname="Булдышов", aliases=["Булдышев"]),
       reject=[Reject(Birth(Date(1817, 9, 17)))])

person("marija_rodionovna_buldyshova",
       mention("r1:Журавкино/57-6-172/1837/marriage/15/bride", "marija_rodionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f42/mother", "marija_rodionovna_buldysheva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m9/mother", "marija_rodionovna_buldysheva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m23/mother", "mavra_rodionovna_buldysheva"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member12", "marija_rodionovna"),
       name=Name(surname="Булдышова", aliases=["Булдышева"]))
