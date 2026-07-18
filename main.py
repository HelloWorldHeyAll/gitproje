import random as r

class Oyuncu:
    HEDEF_PUAN = 200
    def __init__(self, isim):
        self.isim = isim
        self.puan = 0
    
    def kazandi_mi(self):
        return self.puan >= self.HEDEF_PUAN
    
    def sans_tuttu_mu(self, sayi):
        return sayi<70

class Oyun:
    def __init__(self):
        self.sen = Oyuncu('aliiii')
        self.rakip = Oyuncu('huyCuyuu')
    
    def sayi_uret(self):
        return r.randint(1,100)
    
    def puan_artir(self, oyuncu):
        RASTGELE_PUAN = r.randint(1,10)
        oyuncu.puan += RASTGELE_PUAN
        return RASTGELE_PUAN
    
    def puan_eksilt(self, oyuncu):
        RASTGELE_PUAN = r.randint(1,4)
        oyuncu.puan -= RASTGELE_PUAN
        return RASTGELE_PUAN
    
    def baslat(self):
        while not self.sen.kazandi_mi() and self.rakip.kazandi_mi():
            input(f'{self.sen.isim} sırası!')
            sayi = self.sayi_uret()
            if self.sen.sans_tuttu_mu(sayi):
               puan = self.puan_artir(self.sen)
               print(f'ŞANS TUTTU! :) {self.sen.isim}, {puan} puan kazandı ve {self.sen.puan} puana ulaştı!\n')
            else:
                puan = self.puan_eksilt(self.sen)
                print(f'ŞANS TUTMADI! :( {self.sen.isim}, {puan} puan kaybetti ve {self.sen.puan}\'e geriledi\n')
            if not self.sen.kazandi_mi():
                input(f'{self.rakip.isim} sırası!')
                sayi = self.sayi_uret()
                if self.rakip.sans_tuttu_mu(sayi):
                    puan = self.puan_artir(self.rakip)
                    print(f'ŞANS TUTTU! :) {self.rakip.isim}, {puan} puan kazandı ve {self.rakip.puan} puana ulaştı!\n')
                else:
                    puan = self.puan_eksilt(self.rakip)
                    print(f'ŞANS TUTMADI! :( {self.rakip.isim}, {puan} puan kaybetti ve {self.rakip.puan}\'e geriledi!\n')
        
        if self.sen.kazandi_mi():
            print(f'{self.sen.isim} kazandı!')
        else:
            print(f'{self.rakip.isim} kazandı!')
    
                