# Automated Functional Testing of SauceDemo using Selenium

## Objective
To verify the login, cart and checkout functions of https://www.saucedemo.com with automated tests.

## Scope
In scope: login, add/remove cart item, checkout. Out of scope: performance, security, cross-browser.

## Tools
Python, Selenium WebDriver, pytest, pytest-html, Google Chrome.

## Approach
Black-box functional testing with positive and negative cases. Each test starts in a new browser.

## Test cases
| ID | Scenario | Input / action | Expected result | Actual result | Status |
|----|----------|----------------|-----------------|---------------|--------|
| TC01 | Valid login | standard_user | Products page opens | | |
| TC02 | Wrong password | password "wrong" | Mismatch error | | |
| TC03 | Locked user | locked_out_user | Locked-out error | | |
| TC04 | Empty fields | no input | "Username is required" | | |
| TC05 | Add to cart | add backpack | Cart badge shows 1 | | |
| TC06 | Remove from cart | add, then remove | Badge disappears | | |
| TC07 | Missing postcode | name only | "Postal Code is required" | | |
| TC08 | Full checkout | all details | Order confirmation | | |

## How to run
    pip install -r requirements.txt
    pytest -v --html=report.html --self-contained-html

## Results
Total: 8 | Passed: ___ | Failed: ___
(Attach a screenshot of report.html.)

## Conclusion
___
