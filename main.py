from fastapi import FastAPI, HTTPException

app = FastAPI() # This creates your fastapi application. 

# get : show me data, post: add something, put: change something: delete: remove some thing. 
# There exist a universal error list. Item does not exist 404 is a client error.

items = []

@app.get("/") #root directory
def root(): 
    return {"Hello" : "World"}

# Routes are the paths aka urls that define what happens when someone makes a request. They define the different urls. 

@app.post("/items") #root directory
def create_items(item: str): # this is a query parameter. It is a parameter that are passed as a input. 
    items.append(item) # this adds the item to the list of items.
    return items  # this returns the item that was added to the list.

@app.get("/items/{item_id}") # define a rothe with the path. 
def get_items(item_id: int) -> str: # this is a path parameter. It is a parameter that is passed as part of the url. The -> meand it should return a string. 
    if item_id < len(items): # this checks if the item_id is less than the length of the list of items. This is to check if the item_id is valid. 
        return items[item_id] # this returns the item that was retrieved from the list.
    else: # if the item_id is not valid, it will raise an HTTPException with a status code of 404 and a detail message of "Item not found".
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found") # this raises an HTTPException with a status code of 404 and a detail message of "Item not found".
   