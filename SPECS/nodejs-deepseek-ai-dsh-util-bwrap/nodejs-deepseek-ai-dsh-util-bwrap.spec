# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-bwrap
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Bubblewrap argument builders and diagnostic constants for confining a command under a file-effect sandbox policy
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:fdeedfd8bd342084ca00d6b74641761bddbcfac7ae89d5599bdc19f92678cd18
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-bwrap/-/dsh-util-bwrap-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-bwrap) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5

%description
Bubblewrap argument builders and diagnostic constants for confining a command under a file-effect sandbox policy

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-bwrap/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-bwrap/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-bwrap

%changelog
%autochangelog
