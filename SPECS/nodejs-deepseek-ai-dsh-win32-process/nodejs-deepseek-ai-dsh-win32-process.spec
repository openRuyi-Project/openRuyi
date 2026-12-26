# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-win32-process
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared low-level Win32 process, stdio, and Job Object primitives
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7a66a11b8f4ee38fc198c28e7851d620002f10a93b2eba4924338a956b224de8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-win32-process/-/dsh-win32-process-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-win32-process) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
Requires:       npm(koffi) = 3.1.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5

%description
Shared low-level Win32 process, stdio, and Job Object primitives

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-win32-process/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-win32-process/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-win32-process

%changelog
%autochangelog
