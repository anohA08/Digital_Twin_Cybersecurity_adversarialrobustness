from physics_validator import PhysicsValidator

validator = PhysicsValidator()

print(validator.validate(50))
print(validator.validate(10))
print(validator.validate(110))

print(validator.statistics())