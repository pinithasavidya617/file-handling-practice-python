import json
from datetime import datetime
from typing import List, Dict

from models import Product, Customer, Order
from abc import ABC, abstractmethod

from supermarket_app.models import OrderItem


class ProductRepository(ABC):
    @abstractmethod
    def add(self, product: Product) -> None:
        pass

    @abstractmethod
    def get_by_id(self, product_id: str) -> Product:
        pass

    @abstractmethod
    def update(self, product: Product) :
        pass

    @abstractmethod
    def list_products(self) -> List[Product]:
        pass

class CustomerRepository(ABC):

    @abstractmethod
    def add(self, customer: Customer) -> None:
        pass

    @abstractmethod
    def get_by_id(self, cust_id: str) -> Customer:
        pass

    @abstractmethod
    def list_orders(self) -> List[Customer]:
        pass


class OrderRepository(ABC):

    @abstractmethod
    def add(self, order: Order) -> None:
        pass

    @abstractmethod
    def get_by_id(self, order_id: str) -> Order:
        pass

    @abstractmethod
    def update(self, order: Order):
        pass

    @abstractmethod
    def list_orders(self) -> List[Order]:
        pass


class InMemoryProductRepository(ProductRepository):
    def __init__(self):
        self.__products : Dict[str: Product] = {}

    def add(self, product: Product) -> None:
        self.__products[product.product_id] = product

    def get_by_id(self, product_id: str) -> Product:
        return self.__products.get(product_id)

    def update(self, product: Product):
        self.__products[product.product_id] = product

    def list_products(self) -> List[Product]:
        return list(self.__products.values())

class InMemoryCustomerRepository(CustomerRepository):
    def __init__(self):
        self.__customers : Dict[str: Customer] = {}

    def add(self, customer: Customer) -> None:
        self.__customers[customer.cust_id] = customer

    def get_by_id(self, cust_id: str) -> Customer:
        return self.__customers.get(cust_id)

    def list_orders(self) -> List[Customer]:
        return list(self.__customers.values())

class InMemoryOrderRepository(OrderRepository):
    def __init__(self):
        self.__orders : Dict[str : Order] = {}

    def add(self, order: Order) -> None:
        self.__orders[order.order_id] = order

    def get_by_id(self, order_id: str) -> Order:
        return self.__orders.get(order_id)

    def update(self, order: Order):
        self.__orders[order.order_id] = order

    def list_orders(self) -> List[Order]:
        return list(self.__orders.values())

class TextFileProductRepository(ProductRepository):

    def __init__(self, filename: str = "products.txt"):
        self.filename = filename

    def load_products(self) -> Dict[str, Product]:
        try:
            with open(self.filename, "r") as f:
                products_data = json.load(f)
                products = {}

                for product_id, product in products_data.items():
                    products[product_id] = Product(product_id=product["product_id"],
                                                   name=product["name"],
                                                   price=product["price"],
                                                   quantity=product["quantity"]
                                                   )
                return products
        except FileNotFoundError as e:
            print(e)
            return {}

    def save_products(self, prod: Dict[str, Product]):
        try:
            products_data = {}
            for product_id, product in prod.items():
                products_data[product_id] = {"product_id": product.product_id,
                                             "name": product.name,
                                             "price": product.price,
                                             "quantity": product.quantity
                                             }
            with open(self.filename, "w") as f:
                json.dump(products_data, f, indent=3)

        except IOError as e:
            print(e)

    def add(self, product: Product) -> None:
        products:Dict[str, Product] = self.load_products()
        products[product.product_id] = product
        self.save_products(products)

    def get_by_id(self, product_id: str) -> Product:
        products = self.load_products()
        return products.get(product_id)

    def update(self, product: Product):
        products: Dict[str, Product] = self.load_products()
        products[product.product_id] = product
        self.save_products(products)

    def list_products(self) -> List[Product]:
        products = self.load_products()
        return list(products.values())

class CustomerFileRepository(CustomerRepository):
    def __init__(self, filename: str = "customers.txt"):
        self.filename = filename

    def load_customers(self) -> Dict[str, Customer]:
        try:
            with open(self.filename, "r") as f:
                customers_data = json.load(f)
                customers = {}

                for cust_id, customer in customers_data.items():
                    customers[cust_id] = Customer(
                        cust_id=customer["cust_id"],
                        name=customer["name"],
                        email=customer["email"],
                        phone=customer["phone"]
                    )
                return customers
        except FileNotFoundError as e:
            print(e)
            return {}

    def save_customers(self, customers:Dict[str, Customer]):
        try:
            customers_data = {}
            for cust_id, customer in customers.items():
                customers_data[cust_id] = {
                    "cust_id" : customer.cust_id,
                    "name" : customer.name,
                    "email" : customer.email,
                    "phone": customer.phone
                }

            with open(self.filename, "w")as f:
                json.dump(customers_data, f ,indent=3)

        except IOError as e:
            print(e)


    def add(self, customer: Customer) -> None:
        pass

    def get_by_id(self, cust_id: str) -> Customer:
        pass

    def list_orders(self) -> List[Customer]:
        pass


class FileTextOrderRepository(OrderRepository):
    def __init__(self, filename:str = "orders.txt"):
        self.filename = filename

    def load_orders(self) -> Dict[str, Order]:
        try:
            with open(self.filename , "r")as f:
                orders_data = json.load(f)
                orders = {}
                for order_id, order in orders_data.items():
                    items = []
                    for item in order["items"]:
                        items.append(OrderItem(product_id= item["product_id"],
                                               product_name=item["product_name"],
                                               quantity=item["quantity"],
                                               unit_price=item["unit_price"]))

                        orders[order_id] = Order(order_id=order["order_id"],
                                                 cust_id=order["cust_id"],
                                                 customer_name=order["customer_name"],
                                                 created_at=order["created_at"].isoformat(),
                                                 items=items)
            return orders
        except FileNotFoundError as e:
            print(e)
            return  {}

    def save_orders(self,orders: Dict[str, Order] ):
        try:
            orders_data ={}
            for order_id, order in orders.items():
                items = []
                for item in order.items:
                    items.append({
                        "product_id" : item.product_id,
                        "product_name": item.product_name,
                        "quantity" : item.quantity,
                        "unit_price": item.unit_price
                    })
                    orders_data[order_id] = {
                        "order_id" : order.order_id,
                        "cust_id": order.cust_id,
                        "customer_name" : order.customer_name,
                        "created_at" : order.created_at,
                        "items" : items
                    }
            with open(self.filename, "w")as f:
                json.dump(orders_data, f, indent=3)

        except IOError as e:
            print(e)


    def add(self, order: Order) -> None:
        pass

    def get_by_id(self, order_id: str) -> Order:
        pass

    def update(self, order: Order):
        pass

    def list_orders(self) -> List[Order]:
        pass