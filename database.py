

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2483c3e541b84dac8b294316e40d5ccf-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NDM2MTMsInAiOnsicm9hIjp7Im5zIjpbIjdmODdiMmZmLTIxMzAtNGQ5NS04M2I0LTBhNTFlNGU3MzU2MyJdfSwicnciOnsibnMiOlsiN2Y4N2IyZmYtMjEzMC00ZDk1LTgzYjQtMGE1MWU0ZTczNTYzIl19fSwicmlkIjoiMjA0NmEwZDgtYTQ4MC00NTliLTliMTAtNTRjZjBhNTczMjU3In0.e4F8xMw4kbRb9siSAX3Ily8n29SLiNRPKY2ecs-yLhEJAU-vx_Enq9Q2BaC09jnyMDMsc4PYnrnKMZZKyE0uBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

