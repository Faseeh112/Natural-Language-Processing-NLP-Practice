# # Cfg={
# #     'd_type':["int","float","double","bool","char"],
# #     "var":[range(0,9),'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u',"z",'w','x','y','z'],
# #     'assign':'=',
# #     "val":[range(0,9),'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u',"z",'w','x','y','z'],
# #     'end_token':";"
# # }
# # # for k,v in data.items():
# # print(list(Cfg.keys()))
# # def Check(sen):
# #     a=list(Cfg.keys())
# #     for i in range(len(sen)):
# #         if(sen[i] in Cfg[a[i]]):
# #             pass
# #         else:
# #             return False
# #         return True
# # sen=['int' ,'a' ,'=', '1',';']
# # if(Check(sen)):
# #     print("yes")
#
#
# from nltk import pos_tag
# Cfg={
#     'S':['NP','VP'],
#     'NP':['DT','NN'],
#     "VP":['V','NP'],
#     'DT':['the'],
#     "V":['chase','sees'],
#     'NN':['cat','dog']
# }
# Sen=[('the','DT'),('cat','NN'),('chase','V'),("the",'DT'),('dog','NN')]
# ## Full tree triverce
# def chk(cg):
#     a = list(Cfg.keys())
#     for i in range(len(cg)):
#         if( cg[i] not in a):
#             print(cg[i])
#         else:
#             chk(Cfg[cg[i]])
#             print(cg[i])
#
# chk(Cfg["S"])
#
# def is_vaild(root,pair):
#     rule=pair[0]
#     value=pair[1]
#     children=Cfg[root]
#     left_child=children[0]
#     if left_child in Cfg.keys():
#         return (is_vaild(left_child,pair))
#     else:
#         if (left_child == rule):
#             return True
#         else:
#             return False
# print(is_vaild('S',Sen[0]))
# # def Check(root,pair):
# #     a=list(Cfg.keys())
# #     # print(Cfg[pair[1]])
# #     if pair[0] in root:
# #         return True
# #     if pair[1] in root:
# #         return (Check(Cfg[pair[1]],pair))
# #     else:
# #         return False
# # for i in Sen:
# #     print(Check(Cfg['S'],i))
#
#
#
# # def chk(cg):
# #     a = list(Cfg.keys())
# #     if( cg[0] not in a):
# #         print(cg[0])
# #         return
# #     else:
# #         print(cg[0])
# #         chk(Cfg[cg[0]])
# # chk(Cfg["S"])
# # def Check(sen):
# #     a=list(Cfg.keys())
# #     for i in range(len(sen)):
# #         print(sen[i])
# #     for i in Cfg['S']:
# #         print(i)
# #         if i in a:
# #             for j in Cfg[i]:
# #                 print(j)
# #     # for i in range(len(sen)):
# #     #     if(sen[i][0] in Cfg[sen[i][1]]):
# #     #         continue
# #     #     else:
# #     #         return False
# #     #     return True
# #
# # print(Check(Sen))


tree={
    'root':['parentA','parentB'],
    'parentA':['parentC'],
    "parentB":["childC"],
    "parentC":['childA',"childB"]
}
visited=[]
def chk(cg):
    a=tree.keys()
    for i in range(len(cg)):
        if( cg[i] not in a):
            visited.append(cg[i])
        else:
            visited.append(cg[i])
            chk(tree[cg[i]])
visited.append('root')
chk(tree['root'])
print(visited)