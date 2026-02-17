# Voiceflow String-to-Integer Conversion Guide

This guide explains how to handle integer parameters from Voiceflow, which sends all numbers as strings.

## Quick Reference

### For Pydantic Models (Request Bodies)
Use `IntFromStr` type:

```python
from app.utils.voiceflow import IntFromStr
from pydantic import BaseModel, Field

class MyRequest(BaseModel):
    count: IntFromStr = Field(10, description="Item count")
    limit: IntFromStr = Field(..., description="Max limit")
```

### For Query Parameters (URLs)
Use `query_int()` function:

```python
from typing import Union
from fastapi import Query
from app.utils.voiceflow import query_int

@router.get("/items")
async def get_items(
    limit: Union[int, str] = Query(10),
    offset: Union[int, str] = Query(0)
):
    limit_int = query_int(limit)
    offset_int = query_int(offset)
    # Use limit_int and offset_int...
```

## Available Utilities

### 1. `IntFromStr` (Annotated Type)
**Use for:** Pydantic model fields

**Location:** `app.utils.voiceflow.IntFromStr`

**Example:**
```python
from app.utils.voiceflow import IntFromStr

class BookingRequest(BaseModel):
    duration_minutes: IntFromStr = Field(60)
    max_guests: IntFromStr = Field(10)
```

Automatically converts:
- `"60"` → `60`
- `60` → `60`

### 2. `query_int()` (Function)
**Use for:** Query parameters in FastAPI endpoints

**Location:** `app.utils.voiceflow.query_int`

**Example:**
```python
from app.utils.voiceflow import query_int

@router.get("/search")
async def search(
    page: Union[int, str] = Query(1),
    size: Union[int, str] = Query(20)
):
    results = get_results(
        page=query_int(page),
        size=query_int(size)
    )
```

### 3. `str_to_int()` (Low-level Function)
**Use for:** Custom conversion logic

**Location:** `app.utils.voiceflow.str_to_int`

**Example:**
```python
from app.utils.voiceflow import str_to_int

value = str_to_int("42")   # → 42
value = str_to_int(42)     # → 42
```

## Real-World Examples

### Example 1: Pagination Endpoint
```python
from typing import Union
from fastapi import APIRouter, Query
from app.utils.voiceflow import query_int

router = APIRouter()

@router.get("/products")
async def list_products(
    page: Union[int, str] = Query(1),
    limit: Union[int, str] = Query(50)
):
    products = await get_products(
        page=query_int(page),
        limit=query_int(limit)
    )
    return products
```

### Example 2: Booking with Quantity
```python
from pydantic import BaseModel, Field
from app.utils.voiceflow import IntFromStr

class ReservationRequest(BaseModel):
    date: str
    guests: IntFromStr = Field(..., description="Number of guests")
    nights: IntFromStr = Field(1, description="Number of nights")
    
# Both work:
# {"guests": 4, "nights": 2}
# {"guests": "4", "nights": "2"}
```

## Best Practices

1. **Always use `Union[int, str]`** for query parameters that need conversion
2. **Use `IntFromStr`** for Pydantic model fields (cleaner than validators)
3. **Use `query_int()`** for query parameter conversion (one-liner)
4. **Document** that your API accepts both formats in docstrings

## Migration Guide

If you have existing code with manual conversion:

**Before:**
```python
duration_minutes: Union[int, str] = Field(60)

@field_validator('duration_minutes', mode='before')
def convert_to_int(cls, v):
    return int(v) if isinstance(v, str) else v
```

**After:**
```python
duration_minutes: IntFromStr = Field(60)
```

**Before:**
```python
max_results_int = int(max_results) if isinstance(max_results, str) else max_results
```

**After:**
```python
max_results_int = query_int(max_results)
```
