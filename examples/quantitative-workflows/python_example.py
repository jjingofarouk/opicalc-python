"""Run synthetic laboratory or imaging requests from a server-side Python environment."""
import argparse
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def open_without_redirect(request, timeout):
    return build_opener(NoRedirect).open(request, timeout=timeout)


def run_lab(client):
    return client.calculators.compute("method-comparison-deming", {
        "reference_values": "1,2,3,4,5",
        "test_values": "2,4,6,8,10",
    })


def run_imaging(key, open_url=open_without_redirect):
    if not key:
        raise ValueError("Set OPICALC_API_KEY to your sandbox key.")
    request = Request(
        "https://www.opicalc.com/api/v1/imaging/ellipsoid-volume",
        data=json.dumps({"lengthMm": 30, "widthMm": 20, "depthMm": 15}).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        method="POST",
    )
    with open_url(request, timeout=30) as response:
        return {"requestId": response.headers.get("X-Request-Id"), **json.load(response)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", choices=("lab", "imaging"))
    args = parser.parse_args()
    key = os.environ.get("OPICALC_API_KEY")
    if not key:
        parser.error("Set OPICALC_API_KEY to your sandbox key.")
    try:
        if args.workflow == "lab":
            from opicalc import OpiCalc, OpiCalcError
            try:
                result = run_lab(OpiCalc(api_key=key))
            except OpiCalcError as error:
                parser.exit(1, f"API request failed: {error}\n")
        else:
            result = run_imaging(key)
        print(json.dumps(result, indent=2))
    except HTTPError as error:
        parser.exit(1, f"API returned HTTP {error.code}.\n")
    except (URLError, ValueError) as error:
        parser.exit(1, f"Request failed: {error}\n")


if __name__ == "__main__":
    main()
