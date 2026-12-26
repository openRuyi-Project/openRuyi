# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-credentials
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Abstract credential seam (ctx.credentials): settings carry references to secrets, providers own the values
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:59e25b8979f2db3dfbd7be50de1d6c981a555ec6ab5323b1f4608450ab27dce1
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-credentials/-/dsh-credentials-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5

%description
Abstract credential seam (ctx.credentials): settings carry references to secrets, providers own the values

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-credentials/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-credentials/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-credentials

%changelog
%autochangelog
