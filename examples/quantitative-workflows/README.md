# Python laboratory and imaging examples

Use Python 3 and a sandbox key from the [OpiCalc developer portal](https://www.opicalc.com/developers?utm_source=github&utm_medium=developer_referral&utm_campaign=quantitative_python&utm_content=readme#dashboard).

Install the OpiCalc Python client from the repository root with `python -m pip install -e .`. Set `OPICALC_API_KEY` in your environment, then run from this directory

```bash
python python_example.py lab
python python_example.py imaging
```

The laboratory example uses the SDK calculator client. The imaging example calls the documented REST endpoint with Python's standard library. Both use synthetic values and print the response. Successful requests count toward your plan quota. Keep keys on your server and out of source control.

Review the [laboratory guide](https://www.opicalc.com/developers/use-cases/laboratory-method-validation?utm_source=github&utm_medium=developer_referral&utm_campaign=quantitative_python&utm_content=lab) and [imaging guide](https://www.opicalc.com/developers/use-cases/quantitative-imaging?utm_source=github&utm_medium=developer_referral&utm_campaign=quantitative_python&utm_content=imaging) for method limitations. Imaging requests use supplied measurements and do not interpret images.
