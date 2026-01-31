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
    def __init__(self, filename:str = "products.txt"):
        self.filename = filename

    def load_products(self) -> Dict[str, Product]:
        try:
            with open(self.filename, "r")as f:
                products_data = json.load(f) #Deserialization
                products = {}
                for product_id, data in products_data.items():
                    products[product_id] = Product(
                        product_id= data["product_id"],
                        name=data["name"],
                        price=data["price"],
                        quantity=data["quantity"]
                    )
                return products
        except FileNotFoundError as e:
            print(e)
            return {}

    def save_products(self, prod: Dict[str, Product]):
        try:
            products_data = {}

            for product_id, product in prod.items():
                products_data[product_id] = {"product_id" : product.product_id,
                                             "name": product.name,
                                             "price": product.price,
                                             "quantity": product.quantity
                                             }

            with open(self.filename, "w") as f:
                json.dump(products_data, f, indent=2) #Serialization

        except IOError as e:
            print(e)



    def add(self, product: Product) -> None:
        products : Dict[str, Product] = self.load_products()
        products[product.product_id] = product
        self.save_products(products)


    def get_by_id(self, product_id: str) -> Product:
        products = self.load_products()
        return products.get(product_id)

    def update(self, product: Product):
        products : Dict[str, Product] = self.load_products()
        products[product.product_id] = product
        self.save_products(products)

    def list_products(self) -> List[Product]:
        products = self.load_products()
        return list(products.values())


class TextFileCustomerRepository(CustomerRepository):
    def __init__(self, filename:str = "customer.txt"):
        self.filename = filename

    def load_customers(self) -> Dict[str, Customer]:
        try:
            with open(self.filename, "r")as f:
                customer_data = json.load(f)
                customers = {}
                for customer_id, data in customer_data.items():
                    customers[customer_id] = Customer(
                        cust_id=data["customer_id"],
                        name= data["name"],
                        email=data["email"],
                        phone=data["phone"]
                    )
                return customers
        except FileNotFoundError as e:
            print(e)
            return {}

    def save_customers(self, customers: Dict[str, Customer]):
        try:
            customers_data = {}

            for customer_id, customer in customers.items():
                customers_data[customer_id] = {
                    "customer_id" : customer.cust_id,
                    "name" : customer.name,
                    "email" : customer.email,
                    "phone" : customer.phone
                }

            with open(self.filename, "w") as f:
                json.dump(customers_data, f, indent=2)

        except IOError as e:
            print(e)

    def add(self, customer: Customer) -> None:
        customers: Dict[str, Customer] = self.load_customers()
        customers[customer.cust_id] = customer
        self.save_customers(customers)

    def get_by_id(self, cust_id: str) -> Customer:
        customers = self.load_customers()
        return customers.get(cust_id)

    def list_orders(self) -> List[Customer]:
        customers = self.load_customers()
        return list(customers.values())

class TextOrderRepository(OrderRepository):
    def __init__(self, filename:str = "orders.txt"):
        self.filename = filename

    def load_orders(self) -> Dict[str, Order]:
        try:
            with open(self.filename, "r")as f:
                orders_data = json.load(f)
                orders = {} #We want to convert these plain dictionaries(orders_data) into Order objects.
                for order_id, data in orders_data.items():
                    items = []
                    for item in data["items"]:
                        items.append(OrderItem(item["product_id"],
                                               item["product_name"],
                                               item["quantity"],
                                               item["unit_price"]))

                    orders[order_id] = Order(
                        order_id= data["order_id"],
                        cust_id = data["customer_id"],
                        customer_name= data["customer_name"],
                        created_at = datetime.fromisoformat(data["created_at"]),
                        items= items
                    )
                return orders
        except FileNotFoundError as e:
            print(e)
            return {}

    def save_orders(self, orders: Dict[str, Order]):
        try:
            orders_data = {}

            for order_id, order in orders.items():
                items = []
                for item in order.items:
                    items.append({
                        "product_id": item.product_id,
                        "product_name" : item.product_name,
                        "quantity": item.quantity,
                        "unit_price": item.unit_price
                    })

                orders_data[order_id] = {
                    "order_id" : order.order_id,
                    "customer_id" : order.cust_id,
                    "customer_name" : order.customer_name,
                    "created_at" : order.created_at.isoformat(),
                    "items" : items
                }
            with open(self.filename, "w")as f:
                json.dump(orders_data, f, indent=2)

        except IOError as e:
            print(e)


    def add(self, order: Order) -> None:
        orders : Dict[str, Order] = self.load_orders()
        orders[order.order_id] = order
        self.save_orders(orders)

    def get_by_id(self, order_id: str) -> Order:
        orders = self.load_orders()
        return orders.get(order_id)

    def update(self, order: Order):
        orders: Dict[str, Order] = self.load_orders()
        orders[order.order_id] = order
        self.save_orders(orders)

    def list_orders(self) -> List[Order]:
        orders = self.load_orders()
        return list(orders.values())


if __name__ == "__main__":
    products = {"p-001" : Product("p-001", "laptop", 12350, 2)}
    product_repo = TextFileProductRepository()
    product_repo.save_products(products)

    customers = {"c-001" : Customer("c-001", "Amal", "aaaaa", "071254785")}
    cust_repo = TextFileCustomerRepository()
    cust_repo.save_customers(customers)

    orders = {"order1": Order("001", "c1", "dinal", datetime.now(), [OrderItem("6454654", "hdjh", 5500, 555)])}
    order_repo = TextOrderRepository()
    order_repo.save_orders(orders)