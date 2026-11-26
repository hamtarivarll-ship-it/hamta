class Product:
    def __init__(self,pid,name,price,stock):
        
        self._pid=pid
        self._name=name
        self._price=price
        self._stock=stock
    """ایجاد یک لیست  از محصولات"""
    def show_product(self):
        return self._pid,self._name,self._price,self._stock 
laptob=Product(1,"macbook",20,110)
casee=Product(2,"lenovo",440,63)
maose=Product(3,"sony",586,778)
products=[laptob,casee,maose]
card=[]
class Store:
    def __init__(self,products):
        self._products=products
        self._card=[]
        self._orders = []
    """نشان دادن دونه به دونه ی محصولات"""
    def show_products(self):
        for product in self._products:
            print(product.show_product())
    """پیدا کردن محصول مورد نظر """
    def add_to_cart(self,pid,quantity):
         for product in self._products:
            if product._pid==pid:
                    print("Product found")
                    """و در ضورت وحود اضافه کردن به کارت خرید """
                    if  product._stock < quantity:
                            print("Not enough stock")
                            return
                    self._card.append({"product":product,"quantity":quantity})
                    print("Added to cart")
                    return
         print("Product not found")
    """مجموع خرید ما"""
    def calculate_total(self):
          totale=0
          for item in self._card:
               product = item["product"]
               quantity = item["quantity"]
               totale += product._price * quantity
          return totale
    """در اخر صورت حساب و گرفتن تخفیف"""
    def checkout(self,customer, discount=0):
          if not self._card:
               print("Cart is empty")
               return
          total = self.calculate_total()
          total -= total * discount / 100
          for item in self._card:
            product = item["product"]
            quantity = item["quantity"]
            product._stock -= quantity
          self._orders.append({
                "customer": customer,
                "total": total
            })
          self._card.clear()
    """لیست خرید نهایی مشتری"""
    def show_orders(self):
         for order in self._orders:
              print(order["customer"], order["total"])
              
                            
stor=Store(products)
stor.add_to_cart(1, 2)
stor.checkout("Ali", 10)
stor.show_orders()
stor.show_products()