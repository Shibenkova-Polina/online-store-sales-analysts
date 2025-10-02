create table order_analysis (
	id_report integer,
	number_of_orders integer,
	report_date date,
	cost_of_orders numeric
);

create table product_analysis (
	id_report integer,
	id_product integer,
	number_of_purchases integer,
	unit_cost numeric,
	date_start date,
	date_end date
);
