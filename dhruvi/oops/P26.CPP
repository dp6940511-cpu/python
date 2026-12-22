#include<iostream.h>
#include<conio.h>
void main()
{
    int a[20],n,i,j,c;
    clrscr();

    cout<<"Enter number of elements: ";
    cin>>n;

    for(i=0;i<n;i++)
    {
	cout<<"a["<<i<<"]:";
	cin>>a[i];
    }

    for(i=0;i<n;i++)
    {
	c=1;
	for(j=0;j<i;j++)
	{
	    if(a[i]==a[j])
		break;
	}

	if(j==i)
	{
	    for(j=i+1;j<n;j++)
	    {
		if(a[i]==a[j])
		    c++;
	    }

	    cout<<a[i]<<" = "<<c<<"\n";
	}
    }

    getch();
}