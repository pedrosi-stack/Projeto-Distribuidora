CREATE TABLE fabrica (
    id_fabrica SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cnpj VARCHAR(18) UNIQUE,
    telefone VARCHAR(20),
    endereco VARCHAR(255),
    cidade VARCHAR(100),
    estado VARCHAR(2)
);

create table usuarios (
	id_usuario SERIAL primary key,
	nome varchar(255) not null,
	email varchar(255) unique not null,
	senha varchar(255) not null,
	tipo varchar(10) not null
		check (tipo in ('admin', 'cliente'))
);

select * from usuarios u 
 
 
CREATE TABLE produto (
    id_produto SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    categoria VARCHAR(100),
    preco NUMERIC(10,2) NOT NULL,
    estoque INT NOT NULL,
    unidade_medida VARCHAR(20),
    id_fabrica INT NOT NULL REFERENCES fabrica(id_fabrica)
);

select * from produto p 

CREATE TABLE cliente (
    id_cliente SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cnpj_cpf VARCHAR(18) UNIQUE,
    telefone VARCHAR(20),
    email VARCHAR(255), 
    endereco VARCHAR(255),
    cidade VARCHAR(100),
    estado VARCHAR(2)
);

select * from cliente c 

CREATE TABLE pedido (
    id_pedido SERIAL PRIMARY KEY,
    data_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50),
    valor_total NUMERIC(10,2),
    observacao TEXT,
    id_cliente INT NOT NULL REFERENCES cliente(id_cliente)
);

select * from pedido p 
 
CREATE TABLE item (
    id_item SERIAL PRIMARY KEY,
    quantidade INT NOT NULL,
    preco_unitario NUMERIC(10,2) NOT NULL,
    id_produto INT NOT NULL REFERENCES produto(id_produto),
    id_pedido INT NOT NULL REFERENCES pedido(id_pedido)
);

select * from item i 
 
CREATE TABLE entrega (
    id_entrega SERIAL PRIMARY KEY,
    data_envio TIMESTAMP,
    data_prevista TIMESTAMP,
    data_entrega TIMESTAMP,
    status_entrega VARCHAR(50),
    transportadora VARCHAR(255),
    endereco_entrega VARCHAR(255),
    id_pedido INT NOT NULL UNIQUE REFERENCES pedido(id_pedido)
);

select * from entrega e 

