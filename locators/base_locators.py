class DynamicLocators:
    def __init__(self, by, template):
        self.by = by
        self.template = template

    def format(self, *args, **kwargs):
        return (self.by, self.template.format(*args, **kwargs))
