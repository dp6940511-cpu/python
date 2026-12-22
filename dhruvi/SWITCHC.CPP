#include<iostream.h>
#include<conio.h>
void main()
{
	int c;
	clrscr();

	cout<<"Enter choice :";
	cin>>c;

	switch(c)
	{
		case 1:
			cout<<"\none";
			break;
		case 2:
			cout<<"\ntwo";
			break;
		case 3:
			cout<<"\nthree";
			break;
		case 4:
			cout<<"\nfour";
			break;
		case 5:
			cout<<"\nfive";
			break;
		case 6:
			cout<<"\nsix";
			break;
		case 7:
			cout<<"\nseven";
			break;
		case 8:
			cout<<"\neight";
			break;
		case 9:
			cout<<"\nnine";
			break;
		case 0:
			cout<<"\nzero";
			break;
		default:
			cout<<"Enter right choice..";
	}


getch();
}