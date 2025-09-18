import argparse
import os


parse = argparse.ArgumentParser(description='PyTorch Polyp Segmentation')

"-------------------data option--------------------------"
parse.add_argument('--root', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/LDNet-main/', required=False)
# parse.add_argument('--root', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/LDNet-main/', required=False)
parse.add_argument('--dataset', type=str, default='PolypDataset')
# parse.add_argument('--train_data_dir', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/LDNet-main/data/Kvasir-SEG/')
# parse.add_argument('--valid_data_dir', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/LDNet-main/data/Kvasir-SEG/')

parse.add_argument('--test_data_dir', type=str, default='data/CVC-ColonDB')


parse.add_argument('--train_data_dir', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/cvc_dataset/PNG/')
parse.add_argument('--valid_data_dir', type=str, default='/media/jamshid/b0ad3209-9fa7-42e8-a070-b02947a78943/home/jamshid/git_clones/investigation/lesion/cvc_dataset/PNG/')

# Test set:
# Kvasir/test
# CVC-ClinicDB/test
# CVC-ColonDB
# ETIS-LaribPolypDB



"-------------------training option-----------------------"
parse.add_argument('--mode', type=str, default='train', required=False)
parse.add_argument('--nEpoch', type=int, default=80, required=False)
parse.add_argument('--batch_size', type=float, default=64, required=False)
parse.add_argument('--num_workers', type=int, default=4)
parse.add_argument('--use_gpu', type=bool, default=True)
parse.add_argument('--gpu', type=str, default='0')
parse.add_argument('--load_ckpt', type=str, default=None, required=False)
parse.add_argument('--model', type=str, default='LDNet', required=False)
parse.add_argument('--expID', type=int, default=0, required=False)
parse.add_argument('--ckpt_period', type=int, default=5)

"-------------------optimizer option-----------------------"
parse.add_argument('--lr', type=float, default=1e-3)
parse.add_argument('--weight_decay', type=float, default=1e-5)
parse.add_argument('--mt', type=float, default=0.9)
parse.add_argument('--power', type=float, default=0.9)

parse.add_argument('--nclasses', type=int, default=1)
parse.add_argument('--save_img', type=bool, default=False)

opt = parse.parse_args()
