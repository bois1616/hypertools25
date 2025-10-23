def freeze_interface(cls):
    baseline = set(dir(cls))
    def check():
        current = set(dir(cls))
        added = current - baseline - {"_check_interface"}
        if added:
            raise RuntimeError(f"Interface changed: {added}")
    cls._check_interface = check
    return cls

@freeze_interface
class API:
    def get_user(self):
        pass
try:
    API._check_interface()  # OK
    API.new_method = lambda self: None
    API._check_interface()  # RuntimeError
except RuntimeError as e:
    print(e)
