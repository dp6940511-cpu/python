#include<iostream.h>
#include<conio.h>
class minus
{
	int a, b, c;
	public :
	void read( );
	void print( );
	friend void operator - (minus &);
};
void minus :: read( )
{
	cout <<" Enter the value of three number : ";
	cin >> a >> b >> c;
}
void minus :: print( )
{
	cout << "Your values are : " << a << endl << b << endl << c << endl;
}
void operator - (minus &m)
{
	m.a = -m.a;
	m.b = - m.b;
	m.c = - m.c;
}
void main( )
{
	minus m;
	clrscr( );
	m.read( );
	cout << "Before calling changing signs : \n ";
	m.print( );

	- m;
	cout << "After changing sign : \n";
	m.print( );
getch( );
}