IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'InvoiceDB')
BEGIN
    CREATE DATABASE InvoiceDB;
END
GO

USE InvoiceDB;
GO

IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'Invoices')
BEGIN
    CREATE TABLE Invoices (
        Id          INT             PRIMARY KEY IDENTITY(1,1),
        ClientName  NVARCHAR(200)   NOT NULL,
        Amount      DECIMAL(18, 2)  NOT NULL,
        Description NVARCHAR(500)   NOT NULL,
        CreatedAt   DATETIME2       NOT NULL DEFAULT GETUTCDATE()
    );
END
GO

CREATE OR ALTER PROCEDURE sp_CreateInvoice
    @ClientName  NVARCHAR(200),
    @Amount      DECIMAL(18, 2),
    @Description NVARCHAR(500)
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO Invoices (ClientName, Amount, Description)
    VALUES (@ClientName, @Amount, @Description);

    SELECT Id, ClientName, Amount, Description, CreatedAt
    FROM Invoices
    WHERE Id = SCOPE_IDENTITY();
END
GO

CREATE OR ALTER PROCEDURE sp_GetInvoiceById
    @Id INT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT Id, ClientName, Amount, Description, CreatedAt
    FROM Invoices
    WHERE Id = @Id;
END
GO

CREATE OR ALTER PROCEDURE sp_SearchInvoicesByClient
    @ClientName NVARCHAR(200)
AS
BEGIN
    SET NOCOUNT ON;

    SELECT Id, ClientName, Amount, Description, CreatedAt
    FROM Invoices
    WHERE ClientName LIKE '%' + @ClientName + '%'
    ORDER BY CreatedAt DESC;
END
GO
