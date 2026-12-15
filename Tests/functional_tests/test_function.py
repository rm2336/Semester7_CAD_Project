import os, pytest

from playwright.sync_api import Page, expect

def test_create_ingredient(
        page: Page
):
    page.on("request", lambda req: print("REQ:", req.method, req.url))
    page.on("response", lambda res: print("RES:", res.request.method, res.status, res.url))
    page.on("requestfailed", lambda req: print("FAIL:", req.method, req.url, req.failure))
    base = os.environ.get("BASE_URL", "http://localhost:5173").rstrip("/")
    page.goto(f"{base}/ingredients")
    textbox1 = page.get_by_placeholder("Enter name")
    textbox2 = page.get_by_placeholder("Enter price")
    textbox1.fill("Example ingredient")
    textbox2.fill("5")
    button = page.get_by_role("button", name="submit")
    with page.expect_response(
        lambda r: r.url.endswith("/ingredients/")
        and r.request.method == "POST"
        and r.status == 200
    ):
        button.click()

def test_create_recipe(
        page: Page
):
    base = os.environ.get("BASE_URL", "http://localhost:5173").rstrip("/")
    page.goto(f"{base}/ingredients")
    textbox1 = page.get_by_placeholder("Enter name")
    textbox2 = page.get_by_placeholder("Enter price")
    textbox1.fill("Example ingredientlet")
    textbox2.fill("10")
    button = page.get_by_role("button", name="submit")
    with page.expect_response(
        lambda r: r.url.endswith("/ingredients/")
        and r.request.method == "POST"
        and r.status == 200
    ):
        button.click()
    page.goto(f"{base}/recipes")
    textbox3 = page.get_by_placeholder("Enter name")
    textbox4 = page.locator("#description")
    textbox3.fill("Example recipe")
    textbox4.fill("Example description")
    row = page.locator("ul", has_text="Example ingredientlet")
    cb = (
        page.get_by_role("listitem")
        .filter(has_text="Example ingredientlet")
        .get_by_role("checkbox")
    )
    cb.check()
    quantity = (
        page.get_by_role("listitem")
        .filter(has_text="Example ingredientlet")
        .get_by_role("spinbutton")
    )
    quantity.fill("10")
    button2 = page.get_by_role("button", name="Submit")
    with page.expect_response(
        lambda r: r.url.endswith("/recipes/")
        and r.request.method == "POST"
        and r.status == 200
    ):
        button2.click()
    page.goto(base)
    page.reload()
    row2 = page.locator("tr").filter(has_text="Example recipe")
    expect(row2).to_contain_text("100", timeout=15000)




