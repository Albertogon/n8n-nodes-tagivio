import type { ICredentialType, INodeProperties, IAuthenticateGeneric, ICredentialTestRequest, Icon } from 'n8n-workflow';
export class TagivioApi implements ICredentialType {
 icon: Icon = {light:'file:tagivio.svg',dark:'file:tagivio.svg'};
 name='tagivioApi'; displayName='Tagivio API'; documentationUrl='https://tagivio.com/';
 properties: INodeProperties[]=[
  {displayName:'Organization ID',name:'organizationId',type:'string',default:'',required:true},
  {displayName:'API Key',name:'apiKey',type:'string',typeOptions:{password:true},default:'',required:true},
  {displayName:'Credential Test Resource',name:'testResource',type:'options',options:[{name:'Assets',value:'assets'},{name:'Inventory Summary',value:'inventory/summary'}],default:'assets',description:'Select a resource your API key has permission to read.'}
 ];
 authenticate: IAuthenticateGeneric={type:'generic',properties:{headers:{Authorization:'=Bearer {{$credentials.apiKey}}'}}};
 test: ICredentialTestRequest={request:{baseURL:'https://qrhsraqasjgimulluigo.supabase.co/functions/v1/tagivio-external-api/v1/organizations',url:'=/{{$credentials.organizationId}}/{{$credentials.testResource}}',method:'GET',qs:{limit:1}}};
}
