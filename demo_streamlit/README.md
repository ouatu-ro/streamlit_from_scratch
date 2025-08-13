Backend:

```python
state = {
    "slider_1": {"type": "slider", "value":5, "min_value":0, "max_value": 10},
    "slider_2": {"type": "slider", "value":5},
    "write_1": {"type": "text", "value": "The sum is 10"}
}
```

Frontend:

```javascript
<App>
    const state = await fetch_from_db
    for (const [key, component] of Object.entries(state)) {
        <component.type key={key} component={component}/>
    }
</App>

function Slider() {
    function handleChange(newValue) {
        await sendNewValueToBE(key, newValue)
    }
}
```
