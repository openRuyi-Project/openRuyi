# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-tool-worktree
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Model tool that creates and enters a new Git worktree
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ae4408112b252bf7f1fcc9dcee8c5400ff6323abddb9609a7c5d0ca03880fa43
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-tool-worktree/-/dsh-experimental-tool-worktree-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-tool-worktree) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5

%description
Model tool that creates and enters a new Git worktree

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-tool-worktree/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-tool-worktree/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-tool-worktree

%changelog
%autochangelog
