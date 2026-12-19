import type { INodeType, INodeTypeDescription } from 'n8n-workflow';
import { NodeConnectionTypes } from 'n8n-workflow';
export class Tagivio implements INodeType {
 description: INodeTypeDescription={
  displayName:'Tagivio',name:'tagivio',icon:{light:'file:tagivio.svg',dark:'file:tagivio.svg'},subtitle:'={{$parameter.operation + " " + $parameter.resource}}',usableAsTool:true,group:['transform'],version:1,description:'Read asset identities and inventory summaries from Tagivio',defaults:{name:'Tagivio'},
  inputs:[NodeConnectionTypes.Main],outputs:[NodeConnectionTypes.Main],
  credentials:[{name:'tagivioApi',required:true}],
  requestDefaults:{baseURL:'https://qrhsraqasjgimulluigo.supabase.co/functions/v1/tagivio-external-api/v1/organizations',headers:{Accept:'application/json'}},
  properties:[
   {displayName:'Resource',name:'resource',type:'options',noDataExpression:true,options:[{name:'Asset',value:'asset'},{name:'Inventory',value:'inventory'}],default:'asset'},
   {displayName:'Operation',name:'operation',type:'options',noDataExpression:true,displayOptions:{show:{resource:['asset']}},options:[{name:'List Page',value:'list',action:'List a page of assets',routing:{request:{method:'GET',url:'=/{{$credentials.organizationId}}/assets'}}}],default:'list'},
   {displayName:'Operation',name:'operation',type:'options',noDataExpression:true,displayOptions:{show:{resource:['inventory']}},options:[{name:'Get Summary',value:'summary',action:'Get inventory summary',routing:{request:{method:'GET',url:'=/{{$credentials.organizationId}}/inventory/summary'}}}],default:'summary'},
   {displayName:'Page Size',name:'limit',type:'number',typeOptions:{minValue:1,maxValue:100},default:50,description:'Max number of results to return',displayOptions:{show:{resource:['asset'],operation:['list']}},routing:{request:{qs:{limit:'={{$value}}'}}}},
   {displayName:'Additional Options',name:'options',type:'collection',placeholder:'Add Option',default:{},displayOptions:{show:{resource:['asset'],operation:['list']}},options:[{displayName:'Cursor',name:'cursor',type:'string',default:'',description:'Cursor returned by the preceding page',routing:{request:{qs:{cursor:'={{$value || undefined}}'}}}}]}
  ]
 };
}
