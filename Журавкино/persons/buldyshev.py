# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родился 2.07.1840, умер 17.08.1841, «1 год».
person("pankratij_klimentovich_buldyshev",
       mention("r1:Журавкино/57-1-406/1840/birth/m9/child", "pankratij_klimentovich_buldyshev"),
       mention("r1:Журавкино/57-6-225/1841/death/m9/deceased", "pankratij_klimentovich_buldyshev"))

person("praskovja_klimentovna_buldyshova",
       mention("r1:Журавкино/57-6-181/1838/birth/f42/child", "praskovja_klimentovna_buldysheva"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member16", "praskovja_klimentovna"))

# ai: Солдатка. Крестила у Климента Матвеевича Булдышева (1838, женская № 42; 1840, мужская № 9;
# ai: 1842, мужская № 23) и у Ефима Несторовича Кемаева, у него всякий раз вместе с Андреем
# ai: Игнатьевичем Деняпиным (1837, мужская № 16; 1839, женская № 31; 1841, женская № 7). Ирин
# ai: Ивановых в селе больше десятка: эту узнают по тем, с кем она крестила. В 1841 году она названа
# ai: «Цыбиной».
person("irina_ivanovna_buldysheva",
       mention("r1:Журавкино/57-6-172/1837/birth/m16/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f42/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f31/godmother", "irina_ivanovna_buldysheva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m9/godmother", "irina_ivanovna_buldysheva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f7/godmother", "irina_ivanovna_tsybina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m23/godmother", "irina_ivanovna_buldysheva"),
       name=Name(aliases=["Цыбина"]))

person("aleksandr_klimentovich_buldyshev",
       mention("r1:Журавкино/57-1-409/1842/birth/m23/child", "aleksandr_klimentovich_buldyshev"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member13", "aleksandr_klimentovich"))

person("anton_matveevich_buldyshev",
       mention("r1:Журавкино/57-1-405/1839/marriage/10/witness2", "anton_matveevich_buldyshev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m15/godfather", "anton_matveevich_buldyshev"))
