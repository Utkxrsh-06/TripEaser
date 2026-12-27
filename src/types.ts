export type Trip={id:string;name:string;origin:string;destination:string;startDate:string;endDate:string;travelers:number;members:string[];type:string;interests:string[];pace:string;budget:number;currency:string;notes:string;latitude?:number;longitude?:number;archived:boolean;createdAt:string;updatedAt:string};
export type Activity={id:string;tripId:string;day:number;name:string;location:string;time:string;duration:number;cost:number;category:string;notes:string;source:string;latitude?:number;longitude?:number;position?:number;locked?:boolean};
export type Expense={id:string;tripId:string;title:string;category:string;amount:number;payer:string;participants:string[];date:string;splitMode?:'equal'|'amount'|'percentage'|'shares';allocations?:{member:string;amount:number}[]};
export type PackItem={id:string;tripId:string;name:string;category:string;quantity:number;checked:boolean;notes:string;custom:boolean};
export type Booking={id:string;tripId:string;mode:string;origin:string;destination:string;date:string;provider:string;fare:number;status:string};
export type Settlement={id:string;tripId:string;from:string;to:string;amount:number;createdAt:string;note:string};
