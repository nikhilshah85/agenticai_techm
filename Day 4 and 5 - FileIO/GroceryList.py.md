"""Someone who works (somewhere).

Kindly see line 35 (`GetMaxAllowedLeaveDays`) for my question.

Raises:
    EmployeeConstructionError: Possible when trying to construct an `Employee` if and only if
    too many leave days are given.
"""

from enum import StrEnum, auto


class USD:
    """A quantity in US Dollars, to the precision of whole cents."""
    Integral: int
    Fractional: int
    def __init__(Self: USD, Integral: int, Fractional: int):
        if Fractional < 0:
            raise ValueError("Cents must not be negative.")
        Self.Integral = Integral
        Self.Fractional = Fractional
    def __float__(Self: USD) -> float:
        return Self.Integral + Self.Fractional * 0.01
    def __add__(Left: USD, Right: USD) -> USD:
        return USD(Left.Integral + Right.Integral, Left.Fractional + Right.Fractional)
    def __sub__(Left: USD, Right: USD) -> USD:
        return USD(Left.Integral - Right.Integral, Left.Fractional - Right.Fractional)

class Designation(StrEnum):
    """The primary type of work performed by an `Employee`."""
    Developer = auto()
    HR = auto()
    Accounts = auto()

"""
**Context:** In TypeScript, a "look-up table" is typically created like
```typescript
const LookupTable =
    Object.freeze({
        Foo: "Bar",
        Baz: "FooBar"
        /* ... */
    } as const);
```
where `Object.freeze` prevents mutation, and `as const` types the values as type literals.

**Question:** The `GetMaxAllowedLeaveDays` function prevents the maximum leave days from being modified,
but as we discussed, it is not great ("clunky" I think is one word to describe it).  Is the "pythonic way"
to simply create a regular, mutable `dict`, or is there a nicer way to store the values immutably?
"""  # ruff: ignore[missing-blank-lines-after-top-level-definition]

def GetMaxAllowedLeaveDays(EmployeeDesignation: Designation):
    """For a given designation, the maximum number of leave days for which the Employee may apply."""
    MaxAllowedLeaveDays = {
        Designation.Developer: 5,
        Designation.HR: 3,
        Designation.Accounts: 8
    }

    return MaxAllowedLeaveDays[EmployeeDesignation]

class ApplyLeaveResult():
    """The result of trying to apply leave days to a given `Employee`."""
    Success: bool
    RemainingNumDays: int
    def __init__(Self: ApplyLeaveResult, Success: bool, RemainingNumDays: int):
        Self.Success = Success
        Self.RemainingNumDays = RemainingNumDays

class EmployeeConstructionError(ValueError):
    """An error caused when attempting to construct an employee.  Currently, this occurs if and only if the number of leave days is too high."""
    def __init__(Self: EmployeeConstructionError, ApplyLeaveResult: ApplyLeaveResult) -> None:
        Self.text = (
            "LeaveDaysAvailable exceeds maximum allowed number of leave days" +
            f"({ApplyLeaveResult.NumDays} > {GetMaxAllowedLeaveDays(Designation)})."
        )

class Employee:
    """Someone who works."""
    Num: int
    Name: str
    Designation: Designation
    Salary: USD
    DeptNum: int
    IsPermanent: bool
    LeaveDaysAvailable: int

    def __init__(
            Self: Employee,
            Num: int,
            Name: str,
            Designation: Designation,
            Salary: USD,
            DeptNum: int,
            IsPermanent: bool,
            LeaveDaysAvailable: int
        ) -> None:
        Self.Num = Num
        Self.Name = Name
        Self.Designation = Designation
        Self.Salary = Salary
        Self.DeptNum = DeptNum
        Self.IsPermanent = IsPermanent

        LeaveResult = Self.ApplyLeave(LeaveDaysAvailable)
        if not LeaveResult.Success:
            raise EmployeeConstructionError(LeaveResult)

    def ApplyLeave(Self: Employee, NumDays: int) -> ApplyLeaveResult:
        if NumDays > GetMaxAllowedLeaveDays(Self.Designation) or NumDays > Self.LeaveDaysAvailable:
            return ApplyLeaveResult(False, Self.LeaveDaysAvailable)

        Self.LeaveDaysAvailable -= NumDays
        return ApplyLeaveResult(True, Self.LeaveDaysAvailable)

    def GiveRaise(Self: Employee, Addend: USD) -> USD:
        Self.Salary += Addend
        return Self.Salary
