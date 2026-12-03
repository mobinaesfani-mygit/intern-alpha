# conflict

## first conflict:
تابع اصلی رو ریفکتور کردم 
تست ها هم به ترتیب پشت سر هم قرار دادم

*   cc13ca4 (HEAD -> main) merge(feet/tax-rate): resolve pricing coflicts
|\  
| * 81dc8ca (feat/tax-rate) test(week-04/day-5/team_sim/tests): add test to tax rate.
| * 550ca0c feat(week-04/day-5/team_sim): add tax rate.
* | b4da236 (feat/discount) test(week-04/day-5/team_sim/tests): add test to discount parametr.
* | 6d794c7 feat(week-04/day-5/team_sim): add discount parametr.
|/  
* eeeb6bf test(week-04/day-5/team_sim/tests): add test to pricing function.
* 96d3af5 feat(week-04/day-5/team_sim): add base pricing function.


## second conflict:

<<<<<<< HEAD
def price_with_tax(price, discount=0, rate=0.09):
    return (price - discount) * (1 + rate)
=======
def price_with_tax(price):
    """Return the price after applying a 9% tax."""
    return price * 1.09
>>>>>>> docs/pricing




*   b4f3f54 (HEAD -> main) merge(docs/pricing): resolve conflict docestring
|\  
| * a35d23d (docs/pricing) docs(week-04/day-5/team_sim): add README.
| * 5bcff0d feat(week-04/day-5/team_sim): add docstring.
* | bbcfc5d docs(week-4/day-5/team_sim): add conflict.md
* |   cc13ca4 merge(feet/tax-rate): resolve pricing coflicts
|\ \  
| * | 81dc8ca (feat/tax-rate) test(week-04/day-5/team_sim/tests): add test to tax rate.
| * | 550ca0c feat(week-04/day-5/team_sim): add tax rate.
| |/  
* | b4da236 (feat/discount) test(week-04/day-5/team_sim/tests): add test to discount parametr.
* | 6d794c7 feat(week-04/day-5/team_sim): add discount parametr.
|/  
* eeeb6bf test(week-04/day-5/team_sim/tests): add test to pricing function.
* 96d3af5 feat(week-04/day-5/team_sim): add base pricing function.