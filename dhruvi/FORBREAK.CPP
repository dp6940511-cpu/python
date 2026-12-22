#include<iostream.h>
#include<conio.h>
void main()
{
	int i;
	clrscr();

	for(i=1;i<=10;i++)
	{
		if(i==9)
		{
			break;
		}
		cout<<"\nI : "<<i;
	}

getch();
}