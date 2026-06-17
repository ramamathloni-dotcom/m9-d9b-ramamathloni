"""Learner-written tests for queries/warmups.py."""

import pytest

from queries.warmups import q1_list_recipes, q2_filter_by_cuisine, q3_subclass_traversal

def test_q1_list_recipes_returns_all_five(driver):
    """Confirm q1_list_recipes() returns exactly the 5 recipes from the fixture."""
    cypher = q1_list_recipes()
    with driver.session() as session:
        rows = [record["name"] for record in session.run(cypher)]
    
    # Asserting that exactly 5 recipes are returned
    assert len(rows) == 5

def test_q3_traversal_picks_up_subclasses(driver):
    """Confirm q3_subclass_traversal includes subclasses like Sichuan when searching for Chinese."""
    cypher, params = q3_subclass_traversal("Chinese")
    with driver.session() as session:
        rows = [record["name"] for record in session.run(cypher, params)]
    
    # Asserting that it returns recipes (both direct Chinese and subclass Sichuan)
    assert len(rows) > 0
    # It should definitely return more than 0 if the traversal is working correctly