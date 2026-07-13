from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import SessionLocal
from models import Team
app = FastAPI()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

class TeamCreate(BaseModel):
    country_name : str
    coach_name : str
    group_name : str
    points : int

@app.get('/')
def get_api():
    return{
        'message':'Ket noi thanh cong'
    }
@app.get('/teams/search')
def search_teams(group_name:str,db:Session = Depends(get_db)):
    team = db.query(Team).filter(Team.group_name.ilike(f'%{group_name}%')).all()
    if not team:
        raise HTTPException(
            status_code= 404,
            detail='Khong tim thay doi'
        )
    return{
        'message':'Tim doi tuyen thanh cong',
        'data' : team
    }
@app.get('/teams/sort')
def sort_teams(order:str='desc',db:Session = Depends(get_db)):
    if order.lower() == 'asc':
        team=db.query(Team).order_by(Team.points.asc()).all()
    else:
        team=db.query(Team).order_by(Team.points.desc()).all()
    return {
        'message': 'Sắp xếp đội tuyển thành công',
        'data': team
    }    

@app.get('/teams')
def get_teams(db:Session = Depends(get_db)):
    team = db.query(Team).all()
    return{
        'message':'Lay du lieu thanh cong',
        'data':team
    }
    
@app.get('/teams/{team_id}')
def get_team_detail(team_id:int,db:Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()
    if team is None:
        raise HTTPException(
            status_code= 404,
            detail='Khong tim thay doi'
        )
    return{
        'message':'lay chi tiet doi tuyen thanh cong',
        'data' : team
    }
@app.post('/teams')
def add_team(team: TeamCreate ,db:Session = Depends(get_db)):
    new_team = Team(
        country_name = team.country_name,
        coach_name = team.coach_name,
        group_name = team.group_name,
        points = team.points
    )
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return{
        'message' : 'Them doi thanh cong',
        'data' : new_team
    }
@app.put('/teams/{team_id}')
def add_team(team_id:int,update_team:TeamCreate,db:Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()
    if team is None:
        raise HTTPException(
            status_code= 404,
            detail='Khong tim thay doi'
        )
    team.country_name = update_team.country_name
    team.coach_name = update_team.coach_name
    team.group_name = update_team.group_name
    team.points = update_team.points
    db.commit()
    db.refresh(team)
    return{
        'message':'lay them doi tuyen thanh cong',
        'data' : team
    }
@app.delete('/teams/{team_id}')
def delete_team(team_id:int,db:Session = Depends(get_db)):
    team = db.query(Team).filter(Team.id == team_id).first()
    if team is None:
        raise HTTPException(
            status_code= 404,
            detail='Khong tim thay doi'
        )
    db.delete(team)
    db.commit()
    return{
        'message':'lay xoa doi tuyen thanh cong',
        'data' : team
    }
