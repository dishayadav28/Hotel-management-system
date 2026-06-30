-- Hotel Management System - Database Schema
-- Run this in MySQL before running hotel_management.py

CREATE DATABASE IF NOT EXISTS hotel;
USE hotel;

-- Customer info table
CREATE TABLE cinfo (
    cname VARCHAR(20),
    addr VARCHAR(30),
    indate VARCHAR(10),
    outdate VARCHAR(10)
);

-- Room types and rent
CREATE TABLE chooseroom (
    sno VARCHAR(5),
    roomtype VARCHAR(10),
    rent INTEGER(10)
);

INSERT INTO chooseroom VALUES ('1', 'room A', 1000);
INSERT INTO chooseroom VALUES ('2', 'room B', 2000);
INSERT INTO chooseroom VALUES ('3', 'room C', 3000);
INSERT INTO chooseroom VALUES ('4', 'room D', 4000);

-- Restaurant menu
CREATE TABLE restaurent (
    sno INTEGER(10),
    itemname VARCHAR(10),
    rate INTEGER(10)
);

INSERT INTO restaurent VALUES (1, 'coffee', 10);
INSERT INTO restaurent VALUES (2, 'tea', 10);
INSERT INTO restaurent VALUES (3, 'colddrink', 20);
INSERT INTO restaurent VALUES (4, 'samosa', 10);
INSERT INTO restaurent VALUES (5, 'sandwich', 50);
INSERT INTO restaurent VALUES (6, 'Dhokla', 30);
INSERT INTO restaurent VALUES (7, 'kachori', 10);
INSERT INTO restaurent VALUES (8, 'milk', 20);
INSERT INTO restaurent VALUES (9, 'noodles', 50);
INSERT INTO restaurent VALUES (10, 'pasta', 50);

-- Sports/activities
CREATE TABLE sports (
    sno INTEGER(10),
    sport VARCHAR(10),
    rate INTEGER(10)
);

INSERT INTO sports VALUES (1, 'bowling', 250);
INSERT INTO sports VALUES (2, 'table tennis', 200);
INSERT INTO sports VALUES (3, 'swimming', 300);
