sampler:
	rlaunch --cpu 16 --charged-group is_jg_mp -P 1 --negative-tags=node/gpu-2080ti-0538.host.hh-d.brainpp.cn,node/gpu-2080ti-0262.host.hh-d.brainpp.cn,node/gpu-2080ti-0285.host.hh-d.brainpp.cn --comment='sampler_cri' --memory 164000 python sampler.py
preprocess:
	rlaunch --cpu 8  --gpu 1 --charged-group is_jg_bokeh -P 32 --memory 32000 --negative-tags=node/gpu-2080ti-0538.host.hh-d.brainpp.cn,node/gpu-2080ti-0262.host.hh-d.brainpp.cn,node/gpu-2080ti-0285.host.hh-d.brainpp.cn --comment='cri_preprocess' --preemptible no python preprocess.py
dp_split:
	rlaunch --cpu 8 --charged-group is_jg_sxq_r -P 16 --gpu 0 --memory 34000 --comment='cri_dp' --negative-tags=node/gpu-2080ti-0538.host.hh-d.brainpp.cn,node/gpu-2080ti-0262.host.hh-d.brainpp.cn,node/gpu-2080ti-0285.host.hh-d.brainpp.cn --preemptible no python dp_split.py
train:
	rlaunch --cpu 8 --memory 130000 --gpu 8 --comment='cri_train' \
    --charged-group is_jg_bokeh \
    --negative-tags=node/gpu-2080ti-0538.host.hh-d.brainpp.cn,node/gpu-2080ti-0262.host.hh-d.brainpp.cn,node/gpu-2080ti-0285.host.hh-d.brainpp.cn \
    -- python -m torch.distributed.launch --nproc_per_node=8 --nnodes=1 --node_rank=0 --master_port=14328 train_new.py


