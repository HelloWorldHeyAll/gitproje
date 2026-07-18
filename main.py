import random as r

class Oyuncu:
    HEDEF_PUAN = 20
    def __init__(self, isim):
        self.isim = isim
        self.puan = 0
    
    def kazandi_mi(self):
        return self.puan >= self.HEDEF_PUAN
    
    def sans_tuttu_mu(self, sayi):
        IHTIMAL_ARALIGI = 40
        return sayi< IHTIMAL_ARALIGI

class IOHandler:
    @staticmethod
    def tur_oynat(oyuncu):
        return input(f'{oyuncu.isim} sırası!')
    
    @staticmethod
    def puan_artirma_mesaji(oyuncu, puan):
        print(f'ŞANS TUTTU! :) {oyuncu.isim}, {puan} puan kazandı ve {oyuncu.puan} puana ulaştı!\n')
    
    @staticmethod
    def puan_eksiltme_mesaji(oyuncu, puan):
        print(f'ŞANS TUTMADI! :( {oyuncu.isim}, {puan} puan kaybetti ve {oyuncu.puan}\'e geriledi\n')
    
    @staticmethod
    def kazanani_acikla(oyuncu1, oyuncu2):
        if oyuncu1.kazandi_mi():
            print(f'{oyuncu1.isim} kazandı! 🏆' )
        else:
            print(f'{oyuncu2.isim} kazandı! 🏆' )

class Oyun:
    def __init__(self, io):
        self.sen = Oyuncu('aliiii')
        self.rakip = Oyuncu('huyCuyuu')
        self.io = io
    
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
        while not self.sen.kazandi_mi() and not self.rakip.kazandi_mi():
            self.io.tur_oynat(self.sen)
            sayi = self.sayi_uret()
            if self.sen.sans_tuttu_mu(sayi):
               puan = self.puan_artir(self.sen)
               self.io.puan_artirma_mesaji(self.sen, puan)
            else:
                puan = self.puan_eksilt(self.sen)
                self.io.puan_eksiltme_mesaji(self.sen, puan)
            if not self.sen.kazandi_mi():
                self.io.tur_oynat(self.rakip)
                sayi = self.sayi_uret()
                if self.rakip.sans_tuttu_mu(sayi):
                    puan = self.puan_artir(self.rakip)
                    self.io.puan_artirma_mesaji(self.rakip, puan)
                else:
                    puan = self.puan_eksilt(self.rakip)
                    self.io.puan_eksiltme_mesaji(self.rakip, puan)
        
        self.io.kazanani_acikla(self.sen, self.rakip)
    

input_output = IOHandler()
oyun = Oyun(input_output)
oyun.baslat()