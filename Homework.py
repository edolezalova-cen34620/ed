# Databricks notebook source
# MAGIC %md
# MAGIC Tvým úkolem je vytvořit program pro zjednodušený výpočet daně z nemovitostí. Aplikace bude postavená na principech OOP. Tato daň se vztahuje na pozemky, bytové a komerční prostory. Výše daně se odvíjí od několika faktorů, např. typu nemovitosti, velikosti, lokalitě, kde se nemovitost nachází atd.
# MAGIC
# MAGIC V rámci aplikace nejprve vytvoř třídu Locality, která označuje lokalitu, kde se nemovitost nachází. Třída bude mít atributy name (název katastru/obce) a locality_coefficient (tzv. místní koeficient, který se používá k výpočtu daně).
# MAGIC
# MAGIC Vytvoř třídu Property, která bude reprezentovat nějakou nemovitost. Třída bude mít atribut locality (lokalita, kde se pozemek nachází, bude to objekt třídy Locality).
# MAGIC
# MAGIC Dále vytvoř třídu Estate, která reprezentuje pozemek a je potomkem třídy Property. Třída bude mít atributy locality, estate_type (typ pozemku), area (plocha pozemku v metrech čtverečních). Dále přidej metodu calculate_tax(), která spočítá výši daně pro pozemek a vrátí hodnotu jak celé číslo (pro zaokrouhlení použij funkci ceil() z modulu math). Daň vypočítej pomocí vzorce: plocha pozemku * koeficient dle typu pozemku (atribut estate_type) * místní koeficient. U atributu estate_type následující hodnoty a koeficienty:
# MAGIC
# MAGIC - land (zemědělský pozemek) má koeficient 0.85.
# MAGIC - building site (stavební pozemek) má koeficient 9.
# MAGIC - forrest (les) má koeficient 0.35,
# MAGIC - garden (zahrada) má koeficient 2. 
# MAGIC
# MAGIC Uvažujme tedy například lesní pozemek o ploše 500 metrů čtverečních v lokalitě s místním koeficientem 2. Potom je daň 500 * 0.35 * 2 = 350.
# MAGIC
# MAGIC Vytvoř třídu Residence`, která reprezentuje byt, dům či jinou stavbu a je potomkem třídy Property. Třída bude mít atributy locality, area (podlahová plocha bytu nebo domu) a commercial (pravdivostní hodnota, která určuje, zda se jedná o nemovitost používanou k podnikání). Dále přidej metodu calculate_tax(), která spočítá výši daně pro byt a vrátí hodnotu jako číslo. Daň vypočítej pomocí vzorce: podlahová plocha * koeficient lokality * 15. Pokud je hodnota parametru commercial True, tj. pokud jde o komerční nemovitost, vynásob celou daň číslem 2.
# MAGIC
# MAGIC Příklad výpočtu: Uvažujme tedy například byt (určený k bydlení) o ploše 60 metrů čtverečních v lokalitě s koeficientem 3. Potom je daň 60 * 3 * 15 = 2700. Pokud by stejný byt byl používán k podnikání, daň by byla 60 * 3 * 15 * 2 = 5400.
# MAGIC
# MAGIC

# COMMAND ----------

import  math as m

class Locality:
  def __init__(self, name, locality_coefficient):
    self.name = name
    self.locality_coefficient = locality_coefficient
class Property:
  def __init__(self, loc):
    self.loc = loc
class Estate(Property):  
  def __init__(self, loc, estate_type, area):
    super().__init__(loc)
    self.estate_type = estate_type
    self.area = area
  def calculate_tax(self):
    if self.estate_type == 'land':
      return m.ceil(self.area*self.loc.locality_coefficient*0.85)
    elif self.estate_type == 'building site':
      return m.ceil(self.area*self.loc.locality_coefficient*9)
    elif self.estate_type == 'forrest':
      return m.ceil(self.area*self.loc.locality_coefficient*0.35)
    else:
      return self.area*self.locality_coefficient*2
class Residence(Property):
  def __init__(self, loc, area,commercial):
    super().__init__(loc)   
    self.area=area
    self.commercial=commercial
  def calculate_tax(self):
    if self.commercial:
      return m.ceil(self.area*self.loc.locality_coefficient*15)*2
    else:
      return m.ceil(self.area*self.loc.locality_coefficient*15) 

#test cases
prop1=Estate(Locality('praha',1.6),'forrest',900)
print(prop1.calculate_tax())
prop2=Estate(Locality('manětín',0.8),'land',900)
print(prop2.calculate_tax())
prop3=Residence(Locality('manětín',0.8),120,False)
print(prop3.calculate_tax())
prop4=Residence(Locality('brno',3),90,True)
print(prop4.calculate_tax())

# COMMAND ----------

# MAGIC %md
# MAGIC Vyzkoušej svůj program pomocí následujících nemovitostí:
# MAGIC
# MAGIC - Zemědělský pozemek o ploše 900 metrů čtverečních v lokalitě Manětín s koeficientem 0.8. Daň z této nemovitosti je 900 * 0.85 * 0.8 = 612.
# MAGIC - Dům s podlahovou plochou 120 metrů čtverečních v lokalitě Manětín s koeficientem 0.8. Daň z této nemovitosti je 120 * 0.8 * 15 = 1440.
# MAGIC - Kancelář (tj. komerční nemovitost) s podlahovou plochou 90 metrů čtverečních v lokalitě Brno s koeficientem 3. Daň z této nemovitosti je 90 * 3 * 15 * 2 = 8100.

# COMMAND ----------


prop1=Estate(Locality('praha',1.6),'forrest',900)
print(prop1.calculate_tax())

# COMMAND ----------

prop2=Estate(Locality('manětín',0.8),'land',900)
print(prop2.calculate_tax())
prop3=Residence(Locality('manětín',0.8),120,False)
print(prop3.calculate_tax())
prop4=Residence(Locality('brno',3),90,True)
print(prop4.calculate_tax())

# COMMAND ----------

# MAGIC %md
# MAGIC Bonusy
# MAGIC Tyto bonusy jsou nepovinné a záleží čistě na tobě, zda se do nich pustíš. Jednotlivé části jsou nezávislé, můžeš si tedy vybrat libovolné odrážky a ty vyřešit.
# MAGIC
# MAGIC - Ke třídě Estate a Residence přidej výpisy informací do metody __str__(). Např.: Zemědělský pozemek, lokalita Manětín (koeficient 1), 900 metrů čtverečních, daň 765 Kč.
# MAGIC - Uprav třídu Property na abstraktní třídu. Tato třída totiž nereprezentuje žádnou konkrétní nemovitost, nemovitost totiž musí být pozemek nebo stavba.
# MAGIC - Přidej třídu TaxReport, která bude reprezentovat daňové přiznání. Třída bude mít atributy name (jméno osoby, která přiznání podává) a property_list, což je seznam nemovitostí, které jsou v přiznání uvedeny. Dále přidej metodu add_property(), která bude mít jako parametr objekt (nemovitost, která je součástí přiznání) a vloží ji do seznamu property_list. Dále přidej metodu calculate_tax(), která vypočte daň ze všech nemovitostí v seznamu property_list.
# MAGIC - Podívej se na to, jak fungují tzv. enum třídy. Můžeš si přečíst například tento text. Zkus vytvořit třídu pro typy pozemků (zemědělský pozemek, stavební pozemek, les, zahrada) a použít ji ve třídě Estate. Použití této třídy zabrání, aby byl vytvořen pozemek s neexistujícím typem.

# COMMAND ----------

import  math as m

class Locality:
  def __init__(self, name, locality_coefficient):
    self.name = name
    self.locality_coefficient = locality_coefficient
class Property:
  def __init__(self, loc):
    self.loc = loc
class Estate(Property):  
  def __init__(self, loc, estate_type, area):
    super().__init__(loc)
    self.estate_type = estate_type
    self.area = area
  def __str__(self):
        return f"Zemědělský pozemek, lokalita {self.loc.name}, self.area metrů čtverečních, daň {self.calculate_tax()}."  
  def calculate_tax(self):
    if self.estate_type == 'land':
      return m.ceil(self.area*self.loc.locality_coefficient*0.85)
    elif self.estate_type == 'building site':
      return m.ceil(self.area*self.loc.locality_coefficient*9)
    elif self.estate_type == 'forrest':
      return m.ceil(self.area*self.loc.locality_coefficient*0.35)
    else:
      return self.area*self.locality_coefficient*2
class Residence(Property):
  def __init__(self, loc, area,commercial):
    super().__init__(loc)   
    self.area=area
    self.commercial=commercial
  def calculate_tax(self):
    if self.commercial:
      return m.ceil(self.area*self.loc.locality_coefficient*15)*2
    else:
      return m.ceil(self.area*self.loc.locality_coefficient*15) 
  def __str__(self):
      if self.commercial:
        return f"Komerční nemovitost, lokalita {self.loc.name}, {self.area} metrů čtverečních, daň {self.calculate_tax()}."  
      else :
        return f"Bytová nemovitost, lokalita {self.loc.name}, {self.area} metrů čtverečních, daň {self.calculate_tax()}."  

# COMMAND ----------

prop2=Estate(Locality('manětín',0.8),'land',900)
print(prop2.calculate_tax())
prop3=Residence(Locality('manětín',0.8),120,False)
print(prop3.calculate_tax())
prop4=Residence(Locality('brno',3),90,True)
print(prop4.calculate_tax())

# COMMAND ----------

print(prop2)
print(prop3)