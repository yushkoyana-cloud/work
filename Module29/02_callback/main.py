from typing import Callable, Optional, Any 
from functools import wraps 

app = dict() 


def callback(_func: Optional[Callable] = None, *, route: str) -> Callable: 
    def callback_func_decorator(func: Callable) -> Callable: 
        app[route] = func 

        @wraps(func) 
        def wrapped(*args, **kwargs) -> Any: 
            res = func(*args, **kwargs) 
            return res 

        return wrapped 

    if _func is None: 
        return callback_func_decorator 
    else: 
        return callback_func_decorator(_func) 


@callback(route='//') 
def example() -> str: 
    print('Пример функции, которая возвращает ответ сервера') 
    return 'OK' 


called_func = app.get('//') 
if called_func: 
    response = called_func() 
    print('Ответ:', response) 
else: 
    print('Такого пути нет')
