--
-- PostgreSQL database dump
--

\restrict MKonNbEGiRYuYMXHJObQswGUqk5Lw8p4jVmWo4OTp3eXm3sBeqk2ofbE0xVPSWH

-- Dumped from database version 18.7
-- Dumped by pg_dump version 18.7

-- Started on 2026-11-30 22:18:43

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 224 (class 1259 OID 16423)
-- Name: cliente; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.cliente (
    id_cliente integer NOT NULL,
    nome character varying(255) NOT NULL,
    cnpj_cpf character varying(18),
    telefone character varying(20),
    email character varying(255),
    endereco character varying(255),
    cidade character varying(100),
    estado character varying(2),
    id_usuario integer
);


--
-- TOC entry 223 (class 1259 OID 16422)
-- Name: cliente_id_cliente_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.cliente_id_cliente_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4990 (class 0 OID 0)
-- Dependencies: 223
-- Name: cliente_id_cliente_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.cliente_id_cliente_seq OWNED BY public.cliente.id_cliente;


--
-- TOC entry 230 (class 1259 OID 16475)
-- Name: entrega; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.entrega (
    id_entrega integer NOT NULL,
    data_envio timestamp without time zone,
    data_prevista timestamp without time zone,
    data_entrega timestamp without time zone,
    status_entrega character varying(50),
    transportadora character varying(255),
    endereco_entrega character varying(255),
    id_pedido integer NOT NULL
);


--
-- TOC entry 229 (class 1259 OID 16474)
-- Name: entrega_id_entrega_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.entrega_id_entrega_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4991 (class 0 OID 0)
-- Dependencies: 229
-- Name: entrega_id_entrega_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.entrega_id_entrega_seq OWNED BY public.entrega.id_entrega;


--
-- TOC entry 220 (class 1259 OID 16391)
-- Name: fabrica; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.fabrica (
    id_fabrica integer NOT NULL,
    nome character varying(255) NOT NULL,
    cnpj character varying(18),
    telefone character varying(20),
    endereco character varying(255),
    cidade character varying(100),
    estado character varying(2)
);


--
-- TOC entry 219 (class 1259 OID 16390)
-- Name: fabrica_id_fabrica_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.fabrica_id_fabrica_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4992 (class 0 OID 0)
-- Dependencies: 219
-- Name: fabrica_id_fabrica_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.fabrica_id_fabrica_seq OWNED BY public.fabrica.id_fabrica;


--
-- TOC entry 228 (class 1259 OID 16453)
-- Name: item; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.item (
    id_item integer NOT NULL,
    quantidade integer NOT NULL,
    preco_unitario numeric(10,2) NOT NULL,
    id_produto integer NOT NULL,
    id_pedido integer NOT NULL
);


--
-- TOC entry 227 (class 1259 OID 16452)
-- Name: item_id_item_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.item_id_item_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4993 (class 0 OID 0)
-- Dependencies: 227
-- Name: item_id_item_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.item_id_item_seq OWNED BY public.item.id_item;


--
-- TOC entry 226 (class 1259 OID 16436)
-- Name: pedido; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.pedido (
    id_pedido integer NOT NULL,
    data_pedido timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    status character varying(50),
    valor_total numeric(10,2),
    observacao text,
    id_cliente integer NOT NULL
);


--
-- TOC entry 225 (class 1259 OID 16435)
-- Name: pedido_id_pedido_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.pedido_id_pedido_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4994 (class 0 OID 0)
-- Dependencies: 225
-- Name: pedido_id_pedido_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.pedido_id_pedido_seq OWNED BY public.pedido.id_pedido;


--
-- TOC entry 222 (class 1259 OID 16404)
-- Name: produto; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.produto (
    id_produto integer NOT NULL,
    nome character varying(255) NOT NULL,
    categoria character varying(100),
    preco numeric(10,2) NOT NULL,
    estoque integer NOT NULL,
    unidade_medida character varying(20),
    id_fabrica integer NOT NULL
);


--
-- TOC entry 221 (class 1259 OID 16403)
-- Name: produto_id_produto_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.produto_id_produto_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4995 (class 0 OID 0)
-- Dependencies: 221
-- Name: produto_id_produto_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.produto_id_produto_seq OWNED BY public.produto.id_produto;


--
-- TOC entry 232 (class 1259 OID 32774)
-- Name: usuarios; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.usuarios (
    id_usuario integer NOT NULL,
    nome character varying(255) NOT NULL,
    email character varying(255) NOT NULL,
    senha character varying(255) NOT NULL,
    tipo character varying(10) NOT NULL,
    CONSTRAINT usuarios_tipo_check CHECK (((tipo)::text = ANY ((ARRAY['admin'::character varying, 'cliente'::character varying])::text[])))
);


--
-- TOC entry 231 (class 1259 OID 32773)
-- Name: usuarios_id_usuario_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.usuarios_id_usuario_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 4996 (class 0 OID 0)
-- Dependencies: 231
-- Name: usuarios_id_usuario_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.usuarios_id_usuario_seq OWNED BY public.usuarios.id_usuario;


--
-- TOC entry 4787 (class 2604 OID 16426)
-- Name: cliente id_cliente; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cliente ALTER COLUMN id_cliente SET DEFAULT nextval('public.cliente_id_cliente_seq'::regclass);


--
-- TOC entry 4791 (class 2604 OID 16478)
-- Name: entrega id_entrega; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.entrega ALTER COLUMN id_entrega SET DEFAULT nextval('public.entrega_id_entrega_seq'::regclass);


--
-- TOC entry 4785 (class 2604 OID 16394)
-- Name: fabrica id_fabrica; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fabrica ALTER COLUMN id_fabrica SET DEFAULT nextval('public.fabrica_id_fabrica_seq'::regclass);


--
-- TOC entry 4790 (class 2604 OID 16456)
-- Name: item id_item; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item ALTER COLUMN id_item SET DEFAULT nextval('public.item_id_item_seq'::regclass);


--
-- TOC entry 4788 (class 2604 OID 16439)
-- Name: pedido id_pedido; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.pedido ALTER COLUMN id_pedido SET DEFAULT nextval('public.pedido_id_pedido_seq'::regclass);


--
-- TOC entry 4786 (class 2604 OID 16407)
-- Name: produto id_produto; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.produto ALTER COLUMN id_produto SET DEFAULT nextval('public.produto_id_produto_seq'::regclass);


--
-- TOC entry 4792 (class 2604 OID 32777)
-- Name: usuarios id_usuario; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios ALTER COLUMN id_usuario SET DEFAULT nextval('public.usuarios_id_usuario_seq'::regclass);


--
-- TOC entry 4976 (class 0 OID 16423)
-- Dependencies: 224
-- Data for Name: cliente; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.cliente VALUES (1, 'Pedro Henrique', '008.850.132-23', '(82) 99234-4582', 'pedro@gmail.com', 'cruz das almas, 402', 'maceio', 'AL', NULL);
INSERT INTO public.cliente VALUES (2, 'Leandro Ricardo', '512.354.321-54', '(83) 99342-5434', 'leandro@gmail.com', 'rua velha, 123', 'recife', 'PE', NULL);
INSERT INTO public.cliente VALUES (3, 'Thais Patricia', '002.210.524-51', '(82) 99234-5467', 'thais@gmail.com', 'rua da piedade, 121', 'porto de pedras', 'AL', NULL);
INSERT INTO public.cliente VALUES (4, 'Adson', '000.512,984-87', '(82) 99321-3242', 'adson@gmail.com', 'rua sao joao, 124', 'porto de pedras', 'AL', 2);


--
-- TOC entry 4982 (class 0 OID 16475)
-- Dependencies: 230
-- Data for Name: entrega; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.entrega VALUES (1, NULL, '2026-12-06 00:00:00', NULL, 'Em transporte', 'Master', 'rua sao joao', 1);


--
-- TOC entry 4972 (class 0 OID 16391)
-- Dependencies: 220
-- Data for Name: fabrica; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.fabrica VALUES (1, 'Master Spettos', '12.345.678/0001-95', '(82) 99999-9990', 'Rua Central, 123', 'Maceio', 'AL');


--
-- TOC entry 4980 (class 0 OID 16453)
-- Dependencies: 228
-- Data for Name: item; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.item VALUES (1, 20, 12.00, 3, 1);
INSERT INTO public.item VALUES (2, 30, 13.00, 1, 2);


--
-- TOC entry 4978 (class 0 OID 16436)
-- Dependencies: 226
-- Data for Name: pedido; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.pedido VALUES (1, '2026-11-30 16:02:24.833297', 'Confirmado', 240.00, 'Sem observações', 4);
INSERT INTO public.pedido VALUES (2, '2026-11-30 18:52:11.864426', 'Pendente', 390.00, 'Sem Obs', 4);


--
-- TOC entry 4974 (class 0 OID 16404)
-- Dependencies: 222
-- Data for Name: produto; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.produto VALUES (2, 'Espetinho de Medalhão', 'Carnes', 16.00, 32, '150 Grama', 1);
INSERT INTO public.produto VALUES (4, 'Espetinho de Coração', 'Carnes', 13.00, 30, '120 Grama', 1);
INSERT INTO public.produto VALUES (5, 'Espetinho de Toscana', 'Carnes', 10.00, 90, '80 Grama', 1);
INSERT INTO public.produto VALUES (6, 'Alcatra', 'Carnes', 14.00, 65, '120 Gramas', 1);
INSERT INTO public.produto VALUES (7, 'Alcatra', 'Carne', 13.00, 65, '120 Gramas', 1);
INSERT INTO public.produto VALUES (3, 'Espetinho de Frango', 'Carnes', 12.00, 45, '100 Grama', 1);
INSERT INTO public.produto VALUES (1, 'Espetinho de Carne', 'Carnes', 13.00, 20, '100 Grama', 1);


--
-- TOC entry 4984 (class 0 OID 32774)
-- Dependencies: 232
-- Data for Name: usuarios; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.usuarios VALUES (1, 'Pedro', 'pedro@gmail.com', '$2b$12$NxbwA8dM45EY11G7C4Vxe.9U93H/OpnepchMIJljC28LDxgTiRr5m', 'admin');
INSERT INTO public.usuarios VALUES (2, 'Adson', 'adson@gmail.com', '$2b$12$RrH1WfH4DPTAZnJHZX92S.JIthjTpz2zZoY5qheGf.um7fPaFw7F.', 'cliente');
INSERT INTO public.usuarios VALUES (3, 'Gui', 'gui@gmail.com', '$2b$12$idrsKsVqb7PIId7hejNdDeNqNepRjZXtr9WNPKeg5SZg2rSC62hVK', 'admin');


--
-- TOC entry 4997 (class 0 OID 0)
-- Dependencies: 223
-- Name: cliente_id_cliente_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.cliente_id_cliente_seq', 4, true);


--
-- TOC entry 4998 (class 0 OID 0)
-- Dependencies: 229
-- Name: entrega_id_entrega_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.entrega_id_entrega_seq', 1, true);


--
-- TOC entry 4999 (class 0 OID 0)
-- Dependencies: 219
-- Name: fabrica_id_fabrica_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.fabrica_id_fabrica_seq', 1, true);


--
-- TOC entry 5000 (class 0 OID 0)
-- Dependencies: 227
-- Name: item_id_item_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.item_id_item_seq', 2, true);


--
-- TOC entry 5001 (class 0 OID 0)
-- Dependencies: 225
-- Name: pedido_id_pedido_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.pedido_id_pedido_seq', 2, true);


--
-- TOC entry 5002 (class 0 OID 0)
-- Dependencies: 221
-- Name: produto_id_produto_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.produto_id_produto_seq', 9, true);


--
-- TOC entry 5003 (class 0 OID 0)
-- Dependencies: 231
-- Name: usuarios_id_usuario_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.usuarios_id_usuario_seq', 3, true);


--
-- TOC entry 4801 (class 2606 OID 16434)
-- Name: cliente cliente_cnpj_cpf_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cliente
    ADD CONSTRAINT cliente_cnpj_cpf_key UNIQUE (cnpj_cpf);


--
-- TOC entry 4803 (class 2606 OID 32791)
-- Name: cliente cliente_id_usuario_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cliente
    ADD CONSTRAINT cliente_id_usuario_key UNIQUE (id_usuario);


--
-- TOC entry 4805 (class 2606 OID 16432)
-- Name: cliente cliente_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cliente
    ADD CONSTRAINT cliente_pkey PRIMARY KEY (id_cliente);


--
-- TOC entry 4811 (class 2606 OID 16486)
-- Name: entrega entrega_id_pedido_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.entrega
    ADD CONSTRAINT entrega_id_pedido_key UNIQUE (id_pedido);


--
-- TOC entry 4813 (class 2606 OID 16484)
-- Name: entrega entrega_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.entrega
    ADD CONSTRAINT entrega_pkey PRIMARY KEY (id_entrega);


--
-- TOC entry 4795 (class 2606 OID 16402)
-- Name: fabrica fabrica_cnpj_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fabrica
    ADD CONSTRAINT fabrica_cnpj_key UNIQUE (cnpj);


--
-- TOC entry 4797 (class 2606 OID 16400)
-- Name: fabrica fabrica_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fabrica
    ADD CONSTRAINT fabrica_pkey PRIMARY KEY (id_fabrica);


--
-- TOC entry 4809 (class 2606 OID 16463)
-- Name: item item_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item
    ADD CONSTRAINT item_pkey PRIMARY KEY (id_item);


--
-- TOC entry 4807 (class 2606 OID 16446)
-- Name: pedido pedido_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.pedido
    ADD CONSTRAINT pedido_pkey PRIMARY KEY (id_pedido);


--
-- TOC entry 4799 (class 2606 OID 16416)
-- Name: produto produto_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.produto
    ADD CONSTRAINT produto_pkey PRIMARY KEY (id_produto);


--
-- TOC entry 4815 (class 2606 OID 32789)
-- Name: usuarios usuarios_email_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_email_key UNIQUE (email);


--
-- TOC entry 4817 (class 2606 OID 32787)
-- Name: usuarios usuarios_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.usuarios
    ADD CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario);


--
-- TOC entry 4819 (class 2606 OID 32792)
-- Name: cliente cliente_id_usuario_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.cliente
    ADD CONSTRAINT cliente_id_usuario_fkey FOREIGN KEY (id_usuario) REFERENCES public.usuarios(id_usuario);


--
-- TOC entry 4823 (class 2606 OID 16487)
-- Name: entrega entrega_id_pedido_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.entrega
    ADD CONSTRAINT entrega_id_pedido_fkey FOREIGN KEY (id_pedido) REFERENCES public.pedido(id_pedido);


--
-- TOC entry 4821 (class 2606 OID 16469)
-- Name: item item_id_pedido_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item
    ADD CONSTRAINT item_id_pedido_fkey FOREIGN KEY (id_pedido) REFERENCES public.pedido(id_pedido);


--
-- TOC entry 4822 (class 2606 OID 16464)
-- Name: item item_id_produto_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item
    ADD CONSTRAINT item_id_produto_fkey FOREIGN KEY (id_produto) REFERENCES public.produto(id_produto);


--
-- TOC entry 4820 (class 2606 OID 16447)
-- Name: pedido pedido_id_cliente_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.pedido
    ADD CONSTRAINT pedido_id_cliente_fkey FOREIGN KEY (id_cliente) REFERENCES public.cliente(id_cliente);


--
-- TOC entry 4818 (class 2606 OID 16417)
-- Name: produto produto_id_fabrica_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.produto
    ADD CONSTRAINT produto_id_fabrica_fkey FOREIGN KEY (id_fabrica) REFERENCES public.fabrica(id_fabrica);


-- Completed on 2026-11-30 22:18:44

--
-- PostgreSQL database dump complete
--

\unrestrict MKonNbEGiRYuYMXHJObQswGUqk5Lw8p4jVmWo4OTp3eXm3sBeqk2ofbE0xVPSWH

