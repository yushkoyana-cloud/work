user_permissions = ['admin']
from typing import Callable, Optional, Any
from functools import wraps


def check_permission(_func: Optional[Callable] = None, *, user: str) -> Callable:
    def permission_check_decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapped(*args, **kwargs) -> Any:
            try:
                if user.lower() in user_permissions:
                    return func(*args, **kwargs)
                else:
                    raise PermissionError
            except PermissionError as exc:
                print(f'{type(exc).__name__}: ' 
                      f'У пользователя {user} недостаточно прав, чтобы выполнить функцию {func.__name__}')

        return wrapped

    if _func is None:
        return permission_check_decorator
    else:
        return permission_check_decorator(_func)


user_permissions = ['admin']


@check_permission(user='admin')
def delete_site() -> None:
    print('Удаляем сайт')


@check_permission(user='user_1')
def add_comment() -> None:
    print('Добавляем комментарий')


delete_site()
add_comment()


