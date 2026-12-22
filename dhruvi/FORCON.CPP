#include<iostream.h>
#include<conio.h>
void main()
{
	int i;
	clrscr();

	for(i=1;i<=10;i++)
	{
		if(i==6)
		{
			continue;
		}
		cout<<"\nI : "<<i;
	}

getch();
}